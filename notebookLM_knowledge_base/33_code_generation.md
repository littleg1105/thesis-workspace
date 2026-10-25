# Code: Generation

The LLM-driven generation pipeline. Same code path is used by both baseline and RAG modes — the only difference is whether retrieved KB chunks are injected into the prompt.

- `llm_client.py` — `OllamaClient`: synchronous httpx client for the Ollama HTTP API, with token/latency tracking.
- `generator.py` — orchestrates a single generation (build prompt → call LLM → parse).
- `prompts.py` — prompt templates; system context YAML always injected.
- `schemas.py` — Pydantic models for `UserStory`, `SecurityRequirement`, `GenerationResult`.

---

## src/secreqgen/generation/llm_client.py (315 lines)

```python
"""Ollama LLM client for SecReqGen.

Provides a clean interface to Ollama for text generation with
metrics tracking for thesis analysis.
"""

import time
from dataclasses import dataclass
from typing import Optional

import httpx

from secreqgen.exceptions import GenerationError, LLMConnectionError


@dataclass
class LLMResponse:
    """Response from LLM generation.

    Attributes:
        content: The generated text content.
        model: Name of the model used.
        prompt_tokens: Number of tokens in the prompt.
        completion_tokens: Number of tokens generated.
        total_tokens: Total token count (prompt + completion).
        latency_ms: Time taken for generation in milliseconds.
        raw_response: Full API response for debugging.
    """

    content: str
    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    latency_ms: float
    raw_response: dict


class OllamaClient:
    """Synchronous client for Ollama LLM API.

    Uses httpx for HTTP communication with configurable timeouts
    and retry logic. Tracks token usage and latency for thesis metrics.

    Example:
        >>> client = OllamaClient(model_name="llama3:8b")
        >>> if client.check_health():
        ...     response = client.generate("What is 2+2?")
        ...     print(response.content)
    """

    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model_name: str = "llama3:8b",
        temperature: float = 0.1,
        max_tokens: int = 4096,
        timeout: float = 120.0,
    ) -> None:
        """Initialize the Ollama client.

        Args:
            base_url: Ollama server URL (default: http://localhost:11434).
            model_name: Model to use for generation (default: llama3:8b).
            temperature: Sampling temperature, lower = more focused (default: 0.1).
            max_tokens: Maximum tokens to generate (default: 4096).
            timeout: Request timeout in seconds (default: 120s for slow generation).
        """
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.timeout = timeout

        # Initialize httpx client with timeout
        self._client = httpx.Client(timeout=httpx.Timeout(timeout))

    def __del__(self) -> None:
        """Clean up httpx client on destruction."""
        if hasattr(self, "_client"):
            self._client.close()

    def check_health(self) -> bool:
        """Check if Ollama is running and the model is available.

        Returns:
            True if Ollama is healthy and model is available, False otherwise.
        """
        try:
            # Check if Ollama is running
            response = self._client.get(f"{self.base_url}/api/tags")
            if response.status_code != 200:
                return False

            # Check if the configured model is available
            data = response.json()
            models = data.get("models", [])
            available_names = [m.get("name", "") for m in models]

            # Check for exact match or partial match (e.g., "llama3:8b" in "llama3:8b-instruct")
            return any(
                self.model_name == name or self.model_name in name
                for name in available_names
            )
        except httpx.ConnectError:
            return False
        except Exception:
            return False

    def list_models(self) -> list[str]:
        """List available models on the Ollama server.

        Returns:
            List of model names available on the server.

        Raises:
            LLMConnectionError: If unable to connect to Ollama.
        """
        try:
            response = self._client.get(f"{self.base_url}/api/tags")
            response.raise_for_status()
            data = response.json()
            return [m.get("name", "") for m in data.get("models", [])]
        except httpx.ConnectError as e:
            raise LLMConnectionError(
                "Unable to connect to Ollama server",
                details=f"Is Ollama running? Check: {self.base_url}\nError: {e}",
            )
        except httpx.HTTPStatusError as e:
            raise LLMConnectionError(
                f"Ollama API error: {e.response.status_code}",
                details=str(e),
            )

    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        format: Optional[str] = None,
    ) -> LLMResponse:
        """Generate text completion from a prompt.

        Args:
            prompt: The user prompt to generate from.
            system_prompt: Optional system prompt for context.
            format: Optional format constraint ("json" for JSON mode).

        Returns:
            LLMResponse with generated content and metrics.

        Raises:
            LLMConnectionError: If unable to connect to Ollama.
            GenerationError: If generation fails (timeout, API error, etc.).
        """
        # Build request payload
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            # think: False disables reasoning-mode preamble for thinking
            # models (qwen3.6, deepseek-r1, etc.) that would otherwise
            # consume num_predict on a "thinking" trace and leave the
            # final "response" field empty. No-op for non-thinking models.
            "think": False,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            },
        }

        if system_prompt:
            payload["system"] = system_prompt

        if format:
            payload["format"] = format

        # Track timing
        start_time = time.perf_counter()

        try:
            response = self._client.post(
                f"{self.base_url}/api/generate",
                json=payload,
            )
            response.raise_for_status()
        except httpx.ConnectError as e:
            raise LLMConnectionError(
                "Unable to connect to Ollama server",
                details=f"Is Ollama running? Start with: ollama serve\nURL: {self.base_url}\nError: {e}",
            )
        except httpx.TimeoutException as e:
            raise GenerationError(
                f"Generation timed out after {self.timeout}s",
                details=f"Consider increasing timeout or using a faster model.\nError: {e}",
            )
        except httpx.HTTPStatusError as e:
            raise GenerationError(
                f"Ollama API error: {e.response.status_code}",
                details=f"Response: {e.response.text}",
            )

        # Calculate latency
        latency_ms = (time.perf_counter() - start_time) * 1000

        # Parse response
        try:
            data = response.json()
        except Exception as e:
            raise GenerationError(
                "Failed to parse Ollama response",
                details=f"Response: {response.text[:500]}\nError: {e}",
            )

        # Extract token counts
        # Ollama returns: prompt_eval_count (input), eval_count (output)
        prompt_tokens = data.get("prompt_eval_count", 0)
        completion_tokens = data.get("eval_count", 0)

        return LLMResponse(
            content=data.get("response", ""),
            model=data.get("model", self.model_name),
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
            latency_ms=latency_ms,
            raw_response=data,
        )

    def generate_with_messages(
        self,
        messages: list[dict],
        format: Optional[str] = None,
    ) -> LLMResponse:
        """Generate using chat message format.

        This uses Ollama's /api/chat endpoint for multi-turn conversations.

        Args:
            messages: List of message dicts with "role" and "content" keys.
                     Roles: "system", "user", "assistant"
            format: Optional format constraint ("json" for JSON mode).

        Returns:
            LLMResponse with generated content and metrics.

        Raises:
            LLMConnectionError: If unable to connect to Ollama.
            GenerationError: If generation fails.
        """
        payload = {
            "model": self.model_name,
            "messages": messages,
            "stream": False,
            # think: False disables reasoning-mode preamble; see /api/generate
            # variant above for full rationale.
            "think": False,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            },
        }

        if format:
            payload["format"] = format

        start_time = time.perf_counter()

        try:
            response = self._client.post(
                f"{self.base_url}/api/chat",
                json=payload,
            )
            response.raise_for_status()
        except httpx.ConnectError as e:
            raise LLMConnectionError(
                "Unable to connect to Ollama server",
                details=f"Is Ollama running? Start with: ollama serve\nURL: {self.base_url}\nError: {e}",
            )
        except httpx.TimeoutException as e:
            raise GenerationError(
                f"Generation timed out after {self.timeout}s",
                details=f"Consider increasing timeout or using a faster model.\nError: {e}",
            )
        except httpx.HTTPStatusError as e:
            raise GenerationError(
                f"Ollama API error: {e.response.status_code}",
                details=f"Response: {e.response.text}",
            )

        latency_ms = (time.perf_counter() - start_time) * 1000

        try:
            data = response.json()
        except Exception as e:
            raise GenerationError(
                "Failed to parse Ollama response",
                details=f"Response: {response.text[:500]}\nError: {e}",
            )

        # Chat endpoint returns message content differently
        message = data.get("message", {})
        content = message.get("content", "")

        prompt_tokens = data.get("prompt_eval_count", 0)
        completion_tokens = data.get("eval_count", 0)

        return LLMResponse(
            content=content,
            model=data.get("model", self.model_name),
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=prompt_tokens + completion_tokens,
            latency_ms=latency_ms,
            raw_response=data,
        )

```

---

## src/secreqgen/generation/generator.py (503 lines)

```python
"""Security requirements generator for RAG pipeline.

Orchestrates LLM generation with optional retrieval-augmented context
to generate security requirements from user stories.
"""

from __future__ import annotations

import json
import logging
import re
import time
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING, Callable, Optional

from pydantic import ValidationError

from secreqgen.exceptions import GenerationError
from secreqgen.generation.llm_client import LLMResponse, OllamaClient
from secreqgen.generation.prompts import SecurityRequirementsPromptBuilder
from secreqgen.generation.schemas import (
    ASVSCategory,
    GenerationResult,
    Priority,
    SecurityRequirement,
    ThreatAgentMapping,
    UserStory,
)

# Avoid circular import - import at runtime only
if TYPE_CHECKING:
    from secreqgen.retrieval.retriever import RetrievalResult, SimpleRetriever

logger = logging.getLogger(__name__)


class GenerationMode(str, Enum):
    """Generation mode for requirements."""

    RAG = "rag"  # With retrieval-augmented generation
    ZERO_SHOT = "zero_shot"  # Baseline without retrieval


@dataclass
class GenerationMetrics:
    """Metrics from a generation operation.

    Tracks token usage, latency, and retrieval statistics
    for thesis analysis.
    """

    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    llm_latency_ms: float
    retrieval_latency_ms: Optional[float]  # None for zero-shot
    total_latency_ms: float
    chunks_retrieved: int
    chunks_used: int  # After threshold filtering
    retry_count: int


class SecurityRequirementsGenerator:
    """Generator for security requirements from user stories.

    Combines LLM generation with optional RAG context retrieval to
    produce security requirements. Supports both RAG-enhanced and
    zero-shot (baseline) generation modes for thesis comparison.

    Example:
        >>> generator = SecurityRequirementsGenerator(llm_client, retriever)
        >>> result = generator.generate(user_story, mode=GenerationMode.RAG)
        >>> for req in result.requirements:
        ...     print(f"{req.id}: {req.title}")
    """

    # Regex patterns for JSON extraction
    _JSON_CODE_BLOCK_PATTERN = re.compile(
        r"```(?:json)?\s*([\s\S]*?)\s*```", re.IGNORECASE
    )
    _JSON_OBJECT_PATTERN = re.compile(r"\{[\s\S]*\}")

    def __init__(
        self,
        llm_client: OllamaClient,
        retriever: Optional[SimpleRetriever] = None,
        prompt_builder: Optional[SecurityRequirementsPromptBuilder] = None,
        max_retries: int = 3,
        retry_delay: float = 1.0,
    ) -> None:
        """Initialize the generator.

        Args:
            llm_client: The Ollama client for LLM generation.
            retriever: Optional retriever for RAG mode. If None, only
                zero-shot mode is available.
            prompt_builder: Optional custom prompt builder. If None,
                uses default SecurityRequirementsPromptBuilder.
            max_retries: Maximum retries on JSON parsing failure (default: 3).
            retry_delay: Initial delay between retries in seconds (default: 1.0).
                Uses exponential backoff.
        """
        self.llm_client = llm_client
        self.retriever = retriever
        self.prompt_builder = prompt_builder or SecurityRequirementsPromptBuilder()
        self.max_retries = max_retries
        self.retry_delay = retry_delay

    def generate(
        self,
        user_story: UserStory,
        mode: GenerationMode = GenerationMode.RAG,
        system_context: Optional[str] = None,
    ) -> GenerationResult:
        """Generate security requirements for a user story.

        Args:
            user_story: The user story to generate requirements for.
            mode: Generation mode (RAG or ZERO_SHOT). Default is RAG.
            system_context: Optional system context YAML. If None and
                retriever is available, will fetch from vector store.

        Returns:
            GenerationResult with requirements and metadata.

        Raises:
            GenerationError: If generation fails after all retries.
            ValueError: If RAG mode requested but no retriever available.
        """
        start_time = time.perf_counter()

        # Validate mode
        if mode == GenerationMode.RAG and self.retriever is None:
            raise ValueError(
                "RAG mode requested but no retriever provided. "
                "Either provide a retriever or use ZERO_SHOT mode."
            )

        # Get system context
        if system_context is None and self.retriever is not None:
            system_context = self.retriever.get_system_context()

        # Retrieve context if RAG mode
        retrieved_context = ""
        retrieval_result: Optional[RetrievalResult] = None
        retrieval_latency_ms: Optional[float] = None

        if mode == GenerationMode.RAG and self.retriever is not None:
            retrieval_result = self.retriever.retrieve_for_user_story(user_story)
            retrieval_latency_ms = retrieval_result.retrieval_time_ms
            retrieved_context = self.retriever.format_result_for_prompt(retrieval_result)

        # Build prompt
        if mode == GenerationMode.RAG:
            user_prompt = self.prompt_builder.build_rag_prompt(
                user_story=user_story,
                retrieved_context=retrieved_context,
                system_context=system_context,
            )
        else:
            user_prompt = self.prompt_builder.build_zero_shot_prompt(
                user_story=user_story,
                system_context=system_context,
            )

        system_prompt = self.prompt_builder.build_system_prompt()

        # Generate with retry logic
        response, retry_count = self._generate_with_retry(
            user_prompt=user_prompt,
            system_prompt=system_prompt,
        )

        # Parse response
        requirements, threat_mappings = self._parse_response(
            response=response,
            user_story=user_story,
        )

        total_latency_ms = (time.perf_counter() - start_time) * 1000

        # Build result
        return GenerationResult(
            user_story=user_story,
            requirements=requirements,
            threat_mappings=threat_mappings,
            generated_at=datetime.now(),
            model_used=self.llm_client.model_name,
            rag_enabled=(mode == GenerationMode.RAG),
            retrieval_context=retrieved_context if mode == GenerationMode.RAG else None,
        )

    def generate_batch(
        self,
        user_stories: list[UserStory],
        mode: GenerationMode = GenerationMode.RAG,
        system_context: Optional[str] = None,
        progress_callback: Optional[Callable[[int, int], None]] = None,
    ) -> list[GenerationResult]:
        """Generate requirements for multiple user stories.

        Args:
            user_stories: List of user stories to process.
            mode: Generation mode for all stories.
            system_context: Optional system context (shared across all).
            progress_callback: Optional callback(current, total) for progress updates.

        Returns:
            List of GenerationResult objects.
        """
        results = []
        total = len(user_stories)

        for i, story in enumerate(user_stories):
            if progress_callback:
                progress_callback(i, total)

            result = self.generate(
                user_story=story,
                mode=mode,
                system_context=system_context,
            )
            results.append(result)

        if progress_callback:
            progress_callback(total, total)

        return results

    def _generate_with_retry(
        self,
        user_prompt: str,
        system_prompt: str,
    ) -> tuple[LLMResponse, int]:
        """Generate with retry on JSON parsing failure.

        Args:
            user_prompt: The user prompt to send.
            system_prompt: The system prompt to send.

        Returns:
            Tuple of (LLMResponse, retry_count).

        Raises:
            GenerationError: If all retries exhausted.
        """
        last_error: Optional[Exception] = None
        retry_count = 0

        for attempt in range(self.max_retries):
            try:
                response = self.llm_client.generate(
                    prompt=user_prompt,
                    system_prompt=system_prompt,
                    format="json",  # Enable Ollama JSON mode
                )

                # Try to extract JSON to validate response
                self._extract_json(response.content)

                return response, retry_count

            except json.JSONDecodeError as e:
                last_error = e
                retry_count = attempt + 1
                logger.warning(
                    f"JSON parsing failed (attempt {retry_count}/{self.max_retries}): {e}"
                )

                if attempt < self.max_retries - 1:
                    delay = self.retry_delay * (2**attempt)
                    time.sleep(delay)

        raise GenerationError(
            f"Failed to generate valid JSON after {self.max_retries} attempts",
            details=f"Last error: {last_error}\nLast response: {response.content[:500] if 'response' in dir() else 'N/A'}",
        )

    def _extract_json(self, text: str) -> dict:
        """Extract JSON from LLM response.

        Handles responses wrapped in markdown code blocks (```json ... ```)
        or raw JSON objects.

        Args:
            text: The raw LLM response text.

        Returns:
            Parsed JSON as a dictionary.

        Raises:
            json.JSONDecodeError: If no valid JSON found.
        """
        # First, try to find JSON in markdown code block
        code_block_match = self._JSON_CODE_BLOCK_PATTERN.search(text)
        if code_block_match:
            json_str = code_block_match.group(1).strip()
            return json.loads(json_str)

        # Try to find raw JSON object
        json_match = self._JSON_OBJECT_PATTERN.search(text)
        if json_match:
            json_str = json_match.group(0)
            return json.loads(json_str)

        # Try parsing the entire text as JSON
        return json.loads(text.strip())

    def _parse_response(
        self,
        response: LLMResponse,
        user_story: UserStory,
    ) -> tuple[list[SecurityRequirement], list[ThreatAgentMapping]]:
        """Parse LLM response into structured requirements.

        Args:
            response: The LLM response to parse.
            user_story: The user story (for linking requirements).

        Returns:
            Tuple of (requirements list, threat mappings list).
        """
        data = self._extract_json(response.content)

        requirements = []
        threat_mappings = []

        # Parse requirements
        raw_requirements = data.get("requirements", [])
        for i, raw_req in enumerate(raw_requirements):
            try:
                req = self._parse_requirement(raw_req, user_story, i)
                requirements.append(req)
            except (ValidationError, KeyError, ValueError) as e:
                logger.warning(f"Failed to parse requirement {i}: {e}")
                continue

        # Parse threat mappings if present
        raw_threats = data.get("threat_mappings", [])
        for i, raw_threat in enumerate(raw_threats):
            try:
                threat = self._parse_threat_mapping(raw_threat)
                threat_mappings.append(threat)
            except (ValidationError, KeyError, ValueError) as e:
                logger.warning(f"Failed to parse threat mapping {i}: {e}")
                continue

        return requirements, threat_mappings

    def _parse_requirement(
        self,
        raw: dict,
        user_story: UserStory,
        index: int,
    ) -> SecurityRequirement:
        """Parse a single requirement from raw JSON.

        Args:
            raw: Raw requirement dictionary from LLM.
            user_story: Parent user story.
            index: Index for generating fallback ID.

        Returns:
            Validated SecurityRequirement.
        """
        # Generate ID if not provided or invalid
        req_id = raw.get("id", f"SR-{index + 1:03d}")

        # Normalize ASVS category
        asvs_category = self._normalize_asvs_category(
            raw.get("asvs_category", "V1: Architecture, Design and Threat Modeling")
        )

        # Normalize priority
        priority = self._normalize_priority(raw.get("priority", "medium"))

        # Build requirement
        return SecurityRequirement(
            id=req_id,
            user_story_id=raw.get("user_story_id", user_story.id),
            title=raw.get("title", "Untitled Requirement"),
            description=raw.get("description", ""),
            rationale=raw.get("rationale", ""),
            acceptance_criteria=raw.get("acceptance_criteria", []),
            asvs_category=asvs_category,
            priority=priority,
            implementation_notes=raw.get("implementation_notes"),
            source_references=raw.get("source_references", []),
        )

    def _parse_threat_mapping(self, raw: dict) -> ThreatAgentMapping:
        """Parse a single threat mapping from raw JSON.

        Args:
            raw: Raw threat mapping dictionary from LLM.

        Returns:
            Validated ThreatAgentMapping.
        """
        return ThreatAgentMapping(
            category=raw.get("category", "unknown"),
            attack_vector=raw.get("attack_vector", ""),
            complexity_capability=raw.get("complexity_capability", "intermediate"),
            relevance_ranking=min(5, max(1, int(raw.get("relevance_ranking", 3)))),
        )

    def _normalize_asvs_category(self, value: str) -> ASVSCategory:
        """Normalize ASVS category string to enum value.

        Handles various formats LLMs might produce:
        - "V2: Authentication"
        - "V2"
        - "Authentication"
        - "V2: Authentication Verification Requirements"

        Args:
            value: Raw ASVS category string.

        Returns:
            Matching ASVSCategory enum value.
        """
        value_lower = value.lower().strip()

        # Try exact match first
        for cat in ASVSCategory:
            if value_lower == cat.value.lower():
                return cat

        # Try matching by V-number
        v_match = re.match(r"v?(\d+)", value_lower)
        if v_match:
            v_num = int(v_match.group(1))
            for cat in ASVSCategory:
                if cat.value.startswith(f"V{v_num}:"):
                    return cat

        # Try matching by keyword
        keyword_map = {
            "architecture": ASVSCategory.V1_ARCHITECTURE,
            "design": ASVSCategory.V1_ARCHITECTURE,
            "threat": ASVSCategory.V1_ARCHITECTURE,
            "authentication": ASVSCategory.V2_AUTHENTICATION,
            "auth": ASVSCategory.V2_AUTHENTICATION,
            "session": ASVSCategory.V3_SESSION,
            "access": ASVSCategory.V4_ACCESS_CONTROL,
            "authorization": ASVSCategory.V4_ACCESS_CONTROL,
            "validation": ASVSCategory.V5_VALIDATION,
            "sanitization": ASVSCategory.V5_VALIDATION,
            "encoding": ASVSCategory.V5_VALIDATION,
            "input": ASVSCategory.V5_VALIDATION,
            "cryptograph": ASVSCategory.V6_CRYPTOGRAPHY,
            "encrypt": ASVSCategory.V6_CRYPTOGRAPHY,
            "error": ASVSCategory.V7_ERROR_LOGGING,
            "logging": ASVSCategory.V7_ERROR_LOGGING,
            "data protection": ASVSCategory.V8_DATA_PROTECTION,
            "privacy": ASVSCategory.V8_DATA_PROTECTION,
            "communication": ASVSCategory.V9_COMMUNICATION,
            "transport": ASVSCategory.V9_COMMUNICATION,
            "tls": ASVSCategory.V9_COMMUNICATION,
            "malicious": ASVSCategory.V10_MALICIOUS_CODE,
            "business": ASVSCategory.V11_BUSINESS_LOGIC,
            "file": ASVSCategory.V12_FILES_RESOURCES,
            "resource": ASVSCategory.V12_FILES_RESOURCES,
            "api": ASVSCategory.V13_API_WEB_SERVICE,
            "web service": ASVSCategory.V13_API_WEB_SERVICE,
            "config": ASVSCategory.V14_CONFIGURATION,
        }

        for keyword, category in keyword_map.items():
            if keyword in value_lower:
                return category

        # Default to V1 Architecture
        logger.warning(f"Unknown ASVS category '{value}', defaulting to V1")
        return ASVSCategory.V1_ARCHITECTURE

    def _normalize_priority(self, value: str) -> Priority:
        """Normalize priority string to enum value.

        Args:
            value: Raw priority string.

        Returns:
            Matching Priority enum value.
        """
        value_lower = value.lower().strip()

        priority_map = {
            "critical": Priority.CRITICAL,
            "crit": Priority.CRITICAL,
            "highest": Priority.CRITICAL,
            "high": Priority.HIGH,
            "important": Priority.HIGH,
            "medium": Priority.MEDIUM,
            "med": Priority.MEDIUM,
            "moderate": Priority.MEDIUM,
            "low": Priority.LOW,
            "minor": Priority.LOW,
        }

        return priority_map.get(value_lower, Priority.MEDIUM)

```

---

## src/secreqgen/generation/prompts.py (378 lines)

```python
"""Prompt templates for security requirements generation.

Provides structured prompt management for RAG and zero-shot generation modes,
with support for external template files and variable substitution.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path
from string import Template
from typing import Optional

from secreqgen.generation.schemas import ASVSCategory, Priority, UserStory


@dataclass
class PromptTemplate:
    """A prompt template with variable substitution.

    Attributes:
        name: Unique identifier for the template.
        template: The template string with $variable placeholders.
        required_vars: List of required variable names.
        description: Human-readable description of the template's purpose.
    """

    name: str
    template: str
    required_vars: list[str] = field(default_factory=list)
    description: str = ""

    def format(self, **kwargs) -> str:
        """Format the template with provided variables.

        Args:
            **kwargs: Variable name-value pairs for substitution.

        Returns:
            Formatted template string.

        Raises:
            KeyError: If a required variable is missing.
        """
        # Check for required variables
        missing = [var for var in self.required_vars if var not in kwargs]
        if missing:
            raise KeyError(f"Missing required variables: {missing}")

        # Use safe_substitute to leave unknown variables unchanged
        return Template(self.template).safe_substitute(**kwargs)


# Default system prompt for security requirements generation
SYSTEM_PROMPT_TEMPLATE = """You are an expert Security Requirements Engineer with deep knowledge of:
- OWASP Application Security Verification Standard (ASVS) v4.0
- Secure Software Development Lifecycle (SSDLC) practices
- Cloud security (AWS, Azure, GCP)
- Common web application vulnerabilities and mitigations

Your task is to generate specific, actionable, and testable security requirements based on user stories.

Guidelines:
1. Be SPECIFIC - avoid generic requirements; tailor to the system context
2. Be ACTIONABLE - each requirement should have clear implementation guidance
3. Be TESTABLE - include acceptance criteria that can be verified
4. PRIORITIZE correctly - critical items affect authentication, authorization, or data protection
5. CITE sources - reference ASVS requirements, security standards, or provided documentation
6. Consider THREATS - think about who might attack this functionality and how

Always respond with valid JSON matching the specified schema."""

# RAG-enhanced prompt template
# NOTE: Retrieved context appears BEFORE user story to increase LLM attention weight.
# The instruction is explicit about using the documentation to overcome LLM tendency
# to rely on training knowledge over provided context.
RAG_USER_PROMPT_TEMPLATE = """## System Context
$system_context

## Project Security Documentation (CRITICAL - You MUST use this)
The following security documentation is from the project's own documentation and standards.
You MUST reference this documentation when generating requirements.

$retrieved_context

---

## User Story to Analyze
**ID:** $story_id
**Title:** $story_title

**Story:** $story_text

**Acceptance Criteria:**
$acceptance_criteria

## Task
Generate security requirements for this user story. Prioritize requirements that are supported by the Project Security Documentation above.

INSTRUCTIONS:
1. FIRST, derive requirements from the security documentation above - use specific parameters mentioned (iteration counts, key sizes, algorithms)
2. THEN, supplement with OWASP ASVS best practices for any gaps not covered by the documentation
3. When documentation mentions HOW something works, derive requirements that ensure it is implemented SECURELY
4. Use SPECIFIC values when available (e.g., "600,000 iterations" not "sufficient iterations")
5. Generate 4-6 requirements per user story covering: authentication, authorization, cryptography, data protection

EXAMPLES of documentation-derived requirements:
- If docs say "master key derived using PBKDF2" → Require "PBKDF2-SHA256 with minimum 600,000 iterations"
- If docs say "encrypted with AES-256" → Require "AES-256 encryption with authenticated mode (GCM/CBC-HMAC)"
- If docs say "stored in Keychain" → Require "Platform-specific secure storage (Keychain/DPAPI/Keystore)"

For gaps not covered by documentation, apply OWASP ASVS best practices for the feature area.

## Output Format
Respond with a JSON object containing a "requirements" array. Each requirement must have:
$json_schema

IMPORTANT: Respond ONLY with valid JSON. Do not include any text before or after the JSON."""

# Zero-shot (baseline) prompt template - no retrieved context
ZERO_SHOT_USER_PROMPT_TEMPLATE = """## System Context
$system_context

## User Story
**ID:** $story_id
**Title:** $story_title

**Story:** $story_text

**Acceptance Criteria:**
$acceptance_criteria

## Task
Based on the user story and system context, generate security requirements that:
1. Address potential security risks in implementing this user story
2. Apply OWASP ASVS and security best practices
3. Include specific implementation guidance for the system's technology stack
4. Map to OWASP ASVS categories where applicable

## Output Format
Respond with a JSON object containing a "requirements" array. Each requirement must have:
$json_schema

IMPORTANT: Respond ONLY with valid JSON. Do not include any text before or after the JSON."""


def get_json_schema() -> str:
    """Get the JSON schema description for the expected output format.

    Returns:
        Human-readable description of the JSON schema.
    """
    return """
- id: string (format: "SR-XXX" where XXX is a 3-digit number)
- user_story_id: string (must match the input user story ID)
- title: string (concise title, max 100 characters)
- description: string (detailed requirement description)
- rationale: string (why this requirement is necessary)
- acceptance_criteria: array of strings (testable verification criteria)
- asvs_category: string (one of the OWASP ASVS v4.0 categories)
- priority: string (one of: "critical", "high", "medium", "low")
- implementation_notes: string or null (specific implementation guidance)
- source_references: array of strings (references to standards or documentation)

Valid ASVS categories:
- "V1: Architecture, Design and Threat Modeling"
- "V2: Authentication"
- "V3: Session Management"
- "V4: Access Control"
- "V5: Validation, Sanitization and Encoding"
- "V6: Stored Cryptography"
- "V7: Error Handling and Logging"
- "V8: Data Protection"
- "V9: Communication"
- "V10: Malicious Code"
- "V11: Business Logic"
- "V12: Files and Resources"
- "V13: API and Web Service"
- "V14: Configuration"

Valid priorities: "critical", "high", "medium", "low"
"""


class SecurityRequirementsPromptBuilder:
    """Builder for security requirements generation prompts.

    Supports both RAG-enhanced and zero-shot (baseline) modes,
    with optional loading of custom templates from external files.

    Example:
        >>> builder = SecurityRequirementsPromptBuilder()
        >>> user_story = UserStory(id="US-001", title="Login", story="As a user...")
        >>> prompt = builder.build_rag_prompt(user_story, retrieved_context="...")
    """

    def __init__(self, prompts_dir: Optional[Path] = None) -> None:
        """Initialize the prompt builder.

        Args:
            prompts_dir: Optional directory containing custom prompt templates.
                If provided, templates will be loaded from files:
                - system_prompt.txt
                - rag_user_prompt.txt
                - zero_shot_user_prompt.txt
        """
        self.prompts_dir = prompts_dir
        self._system_template = self._load_template("system_prompt.txt", SYSTEM_PROMPT_TEMPLATE)
        self._rag_template = self._load_template("rag_user_prompt.txt", RAG_USER_PROMPT_TEMPLATE)
        self._zero_shot_template = self._load_template(
            "zero_shot_user_prompt.txt", ZERO_SHOT_USER_PROMPT_TEMPLATE
        )

    def _load_template(self, filename: str, default: str) -> str:
        """Load a template from file or use default.

        Args:
            filename: Name of the template file.
            default: Default template to use if file not found.

        Returns:
            Template string.
        """
        if self.prompts_dir:
            template_path = self.prompts_dir / filename
            if template_path.exists():
                return template_path.read_text()
        return default

    def build_system_prompt(self) -> str:
        """Build the system prompt.

        Returns:
            Formatted system prompt string.
        """
        return self._system_template

    def build_rag_prompt(
        self,
        user_story: UserStory,
        retrieved_context: str,
        system_context: Optional[str] = None,
    ) -> str:
        """Build RAG-enhanced user prompt.

        Args:
            user_story: The user story to generate requirements for.
            retrieved_context: Retrieved security documentation context.
            system_context: Optional system context YAML (tech stack, etc.).

        Returns:
            Formatted user prompt string.
        """
        return self._format_user_prompt(
            template=self._rag_template,
            user_story=user_story,
            system_context=system_context,
            retrieved_context=retrieved_context,
        )

    def build_zero_shot_prompt(
        self,
        user_story: UserStory,
        system_context: Optional[str] = None,
    ) -> str:
        """Build zero-shot baseline prompt.

        Args:
            user_story: The user story to generate requirements for.
            system_context: Optional system context YAML (tech stack, etc.).

        Returns:
            Formatted user prompt string.
        """
        return self._format_user_prompt(
            template=self._zero_shot_template,
            user_story=user_story,
            system_context=system_context,
        )

    def _format_user_prompt(
        self,
        template: str,
        user_story: UserStory,
        system_context: Optional[str] = None,
        retrieved_context: Optional[str] = None,
    ) -> str:
        """Format a user prompt template.

        Args:
            template: The template string to format.
            user_story: The user story data.
            system_context: Optional system context.
            retrieved_context: Optional retrieved context (for RAG mode).

        Returns:
            Formatted prompt string.
        """
        # Format acceptance criteria as bullet list
        if user_story.acceptance_criteria:
            ac_formatted = "\n".join(f"- {ac}" for ac in user_story.acceptance_criteria)
        else:
            ac_formatted = "- No acceptance criteria provided"

        # Build substitution dict
        subs = {
            "story_id": user_story.id,
            "story_title": user_story.title,
            "story_text": user_story.story,
            "acceptance_criteria": ac_formatted,
            "system_context": system_context or "No system context provided.",
            "json_schema": get_json_schema(),
        }

        if retrieved_context is not None:
            subs["retrieved_context"] = retrieved_context

        return Template(template).safe_substitute(subs)

    def get_json_schema(self) -> str:
        """Get the JSON schema description.

        Returns:
            JSON schema description string.
        """
        return get_json_schema()

    def get_valid_asvs_categories(self) -> list[str]:
        """Get list of valid ASVS category strings.

        Returns:
            List of valid ASVS category values.
        """
        return [cat.value for cat in ASVSCategory]

    def get_valid_priorities(self) -> list[str]:
        """Get list of valid priority strings.

        Returns:
            List of valid priority values.
        """
        return [p.value for p in Priority]


def format_retrieved_context(
    chunks: list[str],
    sources: list[str],
    sections: list[str],
    scores: list[float],
) -> str:
    """Format retrieved chunks for injection into prompts.

    Args:
        chunks: List of chunk content strings.
        sources: List of source document paths.
        sections: List of section hierarchies.
        scores: List of similarity scores.

    Returns:
        Formatted context string for prompt injection.
    """
    if not chunks:
        return "No relevant security documentation found."

    formatted_parts = []
    for i, (chunk, source, section, score) in enumerate(
        zip(chunks, sources, sections, scores), 1
    ):
        # Extract filename from path
        source_name = Path(source).name if source else "Unknown"

        # Format section hierarchy
        section_str = section if section else "General"

        formatted_parts.append(
            f"### [{i}] {source_name} > {section_str} (Relevance: {score:.2f})\n{chunk}"
        )

    return "\n\n---\n\n".join(formatted_parts)

```

---

## src/secreqgen/generation/schemas.py (151 lines)

```python
"""Pydantic schemas for security requirements generation."""

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ASVSCategory(str, Enum):
    """OWASP ASVS v4.0 verification categories."""

    V1_ARCHITECTURE = "V1: Architecture, Design and Threat Modeling"
    V2_AUTHENTICATION = "V2: Authentication"
    V3_SESSION = "V3: Session Management"
    V4_ACCESS_CONTROL = "V4: Access Control"
    V5_VALIDATION = "V5: Validation, Sanitization and Encoding"
    V6_CRYPTOGRAPHY = "V6: Stored Cryptography"
    V7_ERROR_LOGGING = "V7: Error Handling and Logging"
    V8_DATA_PROTECTION = "V8: Data Protection"
    V9_COMMUNICATION = "V9: Communication"
    V10_MALICIOUS_CODE = "V10: Malicious Code"
    V11_BUSINESS_LOGIC = "V11: Business Logic"
    V12_FILES_RESOURCES = "V12: Files and Resources"
    V13_API_WEB_SERVICE = "V13: API and Web Service"
    V14_CONFIGURATION = "V14: Configuration"


class Priority(str, Enum):
    """Security requirement priority levels."""

    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class UserStory(BaseModel):
    """Represents a user story input for security requirements generation."""

    id: str = Field(..., description="Unique identifier for the user story")
    title: str = Field(..., description="Brief title of the user story")
    story: str = Field(
        ...,
        description="The user story in format: As a [role], I want [feature] so that [benefit]",
    )
    acceptance_criteria: list[str] = Field(
        default_factory=list,
        description="List of acceptance criteria for the user story",
    )


class SecurityRequirement(BaseModel):
    """Represents a generated security requirement."""

    id: str = Field(..., description="Unique identifier for the requirement")
    user_story_id: str = Field(
        ..., description="ID of the user story this requirement addresses"
    )
    title: str = Field(..., description="Brief title of the security requirement")
    description: str = Field(
        ..., description="Detailed description of the security requirement"
    )
    rationale: str = Field(
        ..., description="Explanation of why this requirement is needed"
    )
    acceptance_criteria: list[str] = Field(
        default_factory=list,
        description="Testable criteria for verifying the requirement is met",
    )
    asvs_category: ASVSCategory = Field(
        ..., description="OWASP ASVS category this requirement belongs to"
    )
    priority: Priority = Field(
        default=Priority.MEDIUM, description="Priority level of the requirement"
    )
    implementation_notes: Optional[str] = Field(
        default=None, description="Optional notes on how to implement the requirement"
    )
    source_references: list[str] = Field(
        default_factory=list,
        description="References to source documents (for RAG-generated requirements)",
    )


class ThreatAgentMapping(BaseModel):
    """Maps threat agents to security requirements."""

    category: str = Field(
        ..., description="Threat agent category (e.g., external_attacker, insider)"
    )
    attack_vector: str = Field(
        ..., description="Potential attack vector for this threat agent"
    )
    complexity_capability: str = Field(
        ..., description="Required capability level (low, intermediate, advanced)"
    )
    relevance_ranking: int = Field(
        ..., ge=1, le=5, description="Relevance ranking from 1 (low) to 5 (high)"
    )


class GenerationResult(BaseModel):
    """Result of security requirements generation for a user story."""

    user_story: UserStory = Field(..., description="The input user story")
    requirements: list[SecurityRequirement] = Field(
        default_factory=list, description="Generated security requirements"
    )
    threat_mappings: list[ThreatAgentMapping] = Field(
        default_factory=list, description="Threat agent mappings for the requirements"
    )
    generated_at: datetime = Field(
        default_factory=datetime.now, description="Timestamp of generation"
    )
    model_used: str = Field(..., description="LLM model used for generation")
    rag_enabled: bool = Field(
        ..., description="Whether RAG was used for generation"
    )
    retrieval_context: Optional[str] = Field(
        default=None, description="Retrieved context used (if RAG enabled)"
    )


class EvaluationResult(BaseModel):
    """Result of evaluating generated requirements against ground truth."""

    precision: float = Field(
        ..., ge=0.0, le=1.0, description="Precision score (0-1)"
    )
    recall: float = Field(..., ge=0.0, le=1.0, description="Recall score (0-1)")
    f1_score: float = Field(..., ge=0.0, le=1.0, description="F1 score (0-1)")
    hallucination_rate: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Rate of hallucinated/unsupported requirements (0-1)",
    )
    true_positives: int = Field(
        default=0, description="Number of correctly matched requirements"
    )
    false_positives: int = Field(
        default=0, description="Number of generated requirements not in ground truth"
    )
    false_negatives: int = Field(
        default=0, description="Number of ground truth requirements not generated"
    )
    matched_requirements: list[tuple[str, str, float]] = Field(
        default_factory=list,
        description="List of (generated_id, ground_truth_id, similarity_score) tuples",
    )

```
