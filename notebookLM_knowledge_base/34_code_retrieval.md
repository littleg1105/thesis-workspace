# Code: Retrieval

ChromaDB-backed vector retrieval used only by RAG mode.

- `vectorstore.py` — thin wrapper around ChromaDB.
- `retriever.py` — `SimpleRetriever` does query-time embedding + kNN search.

---

## src/secreqgen/retrieval/retriever.py (325 lines)

```python
"""Simple semantic retriever for RAG pipeline.

Combines document embedder and vector store for semantic search,
with similarity threshold filtering and context formatting for LLM injection.
"""

import re
import time
from dataclasses import dataclass, field
from typing import Optional

from secreqgen.generation.schemas import UserStory


# Security keyword mapping: maps feature concepts to security terminology
# This bridges the vocabulary gap between user story language and security documentation
SECURITY_KEYWORD_MAP: dict[str, list[str]] = {
    # Authentication & Registration
    "registration": ["password hashing", "key derivation", "PBKDF2", "Argon2", "bcrypt", "account creation", "email verification"],
    "login": ["authentication", "session", "credential", "brute force", "lockout", "failed attempts"],
    "password": ["master password", "key derivation", "PBKDF2", "Argon2", "password policy", "password strength"],
    "authentication": ["session management", "token", "credential storage", "MFA", "multi-factor"],
    "master password": ["key derivation", "PBKDF2", "Argon2", "HKDF", "stretched key", "vault unlock"],

    # Biometric & Device Security
    "biometric": ["secure storage", "keychain", "DPAPI", "keystore", "device key", "fingerprint", "face recognition"],
    "device": ["secure enclave", "hardware security", "TPM", "device binding"],
    "unlock": ["vault decryption", "key derivation", "memory protection", "session"],

    # Two-Factor Authentication
    "2fa": ["TOTP", "WebAuthn", "FIDO2", "authenticator", "backup codes", "recovery codes"],
    "two-factor": ["TOTP", "WebAuthn", "FIDO2", "authenticator", "second factor"],
    "mfa": ["multi-factor", "TOTP", "WebAuthn", "FIDO2", "authenticator"],
    "totp": ["time-based one-time password", "authenticator", "seed", "secret key"],
    "webauthn": ["FIDO2", "passkey", "authenticator", "challenge-response"],

    # Cryptography & Encryption
    "encrypt": ["AES-256", "encryption key", "cipher", "ciphertext", "authenticated encryption", "AEAD"],
    "decrypt": ["decryption", "plaintext", "client-side decryption", "vault unlock"],
    "vault": ["encryption", "zero-knowledge", "client-side", "E2EE", "end-to-end encryption"],
    "credential": ["encrypted storage", "vault item", "secure storage"],

    # File Handling
    "file": ["file validation", "file encryption", "file type", "MIME type", "size limit", "upload"],
    "upload": ["file encryption", "antivirus", "malware scan", "file size", "file type validation"],
    "attachment": ["file encryption", "per-file key", "attachment storage"],

    # Access Control & Sharing
    "share": ["key exchange", "asymmetric encryption", "RSA", "access control", "sharing permissions"],
    "organization": ["RBAC", "role-based access", "collection", "team management"],
    "access": ["authorization", "RBAC", "permissions", "access control", "privilege"],
    "revoke": ["access revocation", "key rotation", "permission removal"],

    # API & Tokens
    "api": ["API token", "rate limiting", "authentication token", "scope", "API key"],
    "token": ["token generation", "cryptographic random", "entropy", "token expiration", "token revocation"],
    "rate": ["rate limiting", "throttling", "brute force protection", "DOS protection"],

    # Session & Memory
    "session": ["session token", "session timeout", "session invalidation", "idle timeout"],
    "memory": ["memory protection", "secure memory", "memory clearing", "sensitive data"],

    # General Security
    "security": ["vulnerability", "threat", "mitigation", "security requirement", "OWASP", "ASVS"],
}
from secreqgen.ingestion.embedder import DocumentEmbedder
from secreqgen.ingestion.metadata import DocumentType
from secreqgen.retrieval.vectorstore import QueryResult, SecReqGenVectorStore


@dataclass
class RetrievalResult:
    """Result from a retrieval operation.

    Attributes:
        chunks: Retrieved chunks that passed the similarity threshold.
        query_text: The original query text.
        total_retrieved: Number of chunks retrieved before filtering.
        above_threshold: Number of chunks above similarity threshold.
        retrieval_time_ms: Time taken for retrieval in milliseconds.
    """

    chunks: list[QueryResult]
    query_text: str
    total_retrieved: int
    above_threshold: int
    retrieval_time_ms: float


class SimpleRetriever:
    """Simple semantic retriever for RAG pipeline.

    Combines the document embedder and vector store to provide semantic
    search with similarity threshold filtering. Designed for the minimum
    viable RAG pipeline - no re-ranking or query expansion.

    Example:
        >>> retriever = SimpleRetriever(vectorstore, embedder)
        >>> result = retriever.retrieve("authentication requirements")
        >>> context = retriever.format_context(result.chunks)
    """

    def __init__(
        self,
        vectorstore: SecReqGenVectorStore,
        embedder: DocumentEmbedder,
        top_k: int = 5,
        similarity_threshold: float = 0.7,
    ) -> None:
        """Initialize the retriever.

        Args:
            vectorstore: The vector store containing embedded documents.
            embedder: The embedder for generating query embeddings.
            top_k: Maximum number of results to retrieve (default: 5).
            similarity_threshold: Minimum similarity score [0-1] to include
                a result (default: 0.7). Lower = more results but less relevant.
        """
        self.vectorstore = vectorstore
        self.embedder = embedder
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

    def retrieve(
        self,
        query: str,
        doc_types: Optional[list[DocumentType]] = None,
        top_k: Optional[int] = None,
    ) -> RetrievalResult:
        """Retrieve relevant chunks for a query.

        Args:
            query: The search query text.
            doc_types: Optional list of document types to search.
                If None, searches all collections except SYSTEM_CONTEXT.
            top_k: Override the default top_k value.

        Returns:
            RetrievalResult with matching chunks and metadata.
        """
        start_time = time.perf_counter()

        # Default to all non-system-context document types
        if doc_types is None:
            doc_types = [
                DocumentType.POLICY,
                DocumentType.ARCHITECTURE,
                DocumentType.STANDARD,
            ]

        k = top_k or self.top_k

        # Generate query embedding
        query_embedding = self.embedder.embed_text(query)

        # Query vector store
        results = self.vectorstore.query(
            query_embedding=query_embedding,
            doc_types=doc_types,
            n_results=k,
        )

        # Filter by similarity threshold
        filtered = [r for r in results if r.similarity >= self.similarity_threshold]

        retrieval_time_ms = (time.perf_counter() - start_time) * 1000

        return RetrievalResult(
            chunks=filtered,
            query_text=query,
            total_retrieved=len(results),
            above_threshold=len(filtered),
            retrieval_time_ms=retrieval_time_ms,
        )

    def retrieve_for_user_story(
        self,
        user_story: UserStory,
        top_k: Optional[int] = None,
    ) -> RetrievalResult:
        """Retrieve context relevant to a user story.

        Builds a query from the user story title, story text, and
        acceptance criteria, then retrieves relevant security documentation.

        Args:
            user_story: The user story to find relevant context for.
            top_k: Override the default top_k value.

        Returns:
            RetrievalResult with matching chunks and metadata.
        """
        query = self._build_query_from_story(user_story)
        return self.retrieve(query, top_k=top_k)

    def _build_query_from_story(self, user_story: UserStory) -> str:
        """Build a security-focused retrieval query from a user story.

        Transforms the user story narrative into a query that uses security
        terminology, bridging the vocabulary gap between functional requirements
        and security documentation.

        Args:
            user_story: The user story to build a query from.

        Returns:
            Query string optimized for security document retrieval.
        """
        # Extract security keywords from the user story
        security_keywords = self._extract_security_keywords(user_story)

        # Build a security-focused query
        parts = []

        # Start with extracted security keywords for better semantic matching
        if security_keywords:
            parts.append("Security requirements: " + " ".join(security_keywords))

        # Add the story title and context
        parts.append(f"Feature: {user_story.title}")

        # Include acceptance criteria as they often contain security-relevant terms
        if user_story.acceptance_criteria:
            parts.append("Requirements: " + "; ".join(user_story.acceptance_criteria))

        return " ".join(parts)

    def _extract_security_keywords(self, user_story: UserStory) -> list[str]:
        """Extract security-related keywords from a user story.

        Analyzes the user story text and maps feature concepts to security
        terminology using the SECURITY_KEYWORD_MAP. This bridges the vocabulary
        gap between user-facing language and security documentation.

        Args:
            user_story: The user story to extract keywords from.

        Returns:
            List of security keywords relevant to the user story.
        """
        # Combine all text for analysis
        text = " ".join([
            user_story.title.lower(),
            user_story.story.lower(),
            " ".join(user_story.acceptance_criteria).lower() if user_story.acceptance_criteria else "",
        ])

        # Track keywords to avoid duplicates
        found_keywords: set[str] = set()

        # Check each security concept in our mapping
        for concept, keywords in SECURITY_KEYWORD_MAP.items():
            # Use word boundary matching to avoid false positives
            # e.g., "password" should match but not "passwords" substring issues
            if re.search(rf'\b{re.escape(concept)}\b', text, re.IGNORECASE):
                # Add the security keywords for this concept
                found_keywords.update(keywords[:3])  # Limit to top 3 per concept to avoid query bloat

        return list(found_keywords)

    def get_system_context(self) -> Optional[str]:
        """Retrieve the system context from the vector store.

        System context is stored in the SYSTEM_CONTEXT collection as a
        single chunk. This is injected into every generation prompt.

        Returns:
            The system context content, or None if not found.
        """
        # For system context, we don't need a real query embedding
        # since we're retrieving all content from a single-item collection.
        # We use a dummy embedding to satisfy the API.
        dummy_embedding = self.embedder.embed_text("system context")

        results = self.vectorstore.query(
            query_embedding=dummy_embedding,
            doc_types=[DocumentType.SYSTEM_CONTEXT],
            n_results=1,
        )

        if results:
            return results[0].content

        return None

    def format_context(
        self,
        chunks: list[QueryResult],
        include_scores: bool = True,
    ) -> str:
        """Format retrieved chunks for injection into prompts.

        Args:
            chunks: List of QueryResult objects to format.
            include_scores: Whether to include similarity scores.

        Returns:
            Formatted context string for prompt injection.
        """
        if not chunks:
            return "No relevant security documentation found."

        # Lazy import to avoid circular dependency
        from secreqgen.generation.prompts import format_retrieved_context

        return format_retrieved_context(
            chunks=[c.content for c in chunks],
            sources=[c.source_document for c in chunks],
            sections=[" > ".join(c.section_hierarchy) for c in chunks],
            scores=[c.similarity for c in chunks] if include_scores else [0.0] * len(chunks),
        )

    def format_result_for_prompt(self, result: RetrievalResult) -> str:
        """Format a retrieval result for injection into prompts.

        Convenience method that extracts chunks from a RetrievalResult
        and formats them.

        Args:
            result: The RetrievalResult to format.

        Returns:
            Formatted context string for prompt injection.
        """
        return self.format_context(result.chunks)

```

---

## src/secreqgen/retrieval/vectorstore.py (390 lines)

```python
"""ChromaDB vector store for SecReqGen.

Provides multi-collection storage organized by document type,
enabling efficient semantic search with metadata filtering.
"""

import logging
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

# Disable ChromaDB's third-party telemetry (sent to PostHog analytics service)
os.environ["CHROMA_TELEMETRY_ENABLED"] = "false"

# Suppress noisy telemetry error logs from ChromaDB/PostHog version mismatch
logging.getLogger("chromadb.telemetry.product.posthog").setLevel(logging.CRITICAL)

import chromadb
import numpy as np
from chromadb.api.models.Collection import Collection
from chromadb.config import Settings

from secreqgen.exceptions import VectorStoreError
from secreqgen.ingestion.chunker import DocumentChunk
from secreqgen.ingestion.metadata import DocumentType


@dataclass
class QueryResult:
    """Result from a vector store query."""

    chunk_id: str
    content: str
    source_document: str
    section_hierarchy: list[str]
    distance: float
    metadata: dict = field(default_factory=dict)

    @property
    def similarity(self) -> float:
        """Convert distance to similarity score (1 - distance for L2).

        ChromaDB uses L2 distance by default. Smaller distance = more similar.
        For normalized vectors, L2 distance ranges from 0 (identical) to 2 (opposite).
        """
        # Clamp to [0, 2] and convert to [0, 1] similarity
        return max(0.0, 1.0 - (self.distance / 2.0))


class SecReqGenVectorStore:
    """Multi-collection vector store for different document types.

    Organizes documents into separate ChromaDB collections by type,
    enabling efficient filtered retrieval. Uses persistent storage
    to maintain the index across sessions.

    Collections:
    - secreqgen_policies: Security policy documents
    - secreqgen_architecture: Architecture documents
    - secreqgen_standards: Security standards (ASVS, CWE, etc.)
    - secreqgen_system_context: System context YAML files
    """

    # Mapping from DocumentType to collection name suffix
    COLLECTIONS = {
        DocumentType.POLICY: "policies",
        DocumentType.ARCHITECTURE: "architecture",
        DocumentType.STANDARD: "standards",
        DocumentType.SYSTEM_CONTEXT: "system_context",
    }

    def __init__(
        self,
        persist_directory: Optional[Path] = None,
        collection_prefix: str = "secreqgen",
    ) -> None:
        """Initialize the vector store.

        Args:
            persist_directory: Directory for ChromaDB persistence.
                If None, uses an ephemeral in-memory client (useful for tests).
            collection_prefix: Prefix for collection names (default: "secreqgen").
        """
        self.collection_prefix = collection_prefix
        self.persist_directory = persist_directory

        # Initialize ChromaDB client with telemetry disabled
        settings = Settings(anonymized_telemetry=False)

        if persist_directory:
            persist_directory.mkdir(parents=True, exist_ok=True)
            self._client = chromadb.PersistentClient(
                path=str(persist_directory),
                settings=settings,
            )
        else:
            # In-memory client for tests
            self._client = chromadb.Client(settings=settings)

        # Cache for collection objects
        self._collections: dict[DocumentType, Collection] = {}

    def _get_collection_name(self, doc_type: DocumentType) -> str:
        """Get the full collection name for a document type.

        Args:
            doc_type: The document type.

        Returns:
            The full collection name with prefix.
        """
        suffix = self.COLLECTIONS.get(doc_type)
        if suffix is None:
            raise VectorStoreError(
                f"No collection mapping for document type: {doc_type}",
                details="Only POLICY, ARCHITECTURE, STANDARD, and SYSTEM_CONTEXT are supported.",
            )
        return f"{self.collection_prefix}_{suffix}"

    def _get_collection(self, doc_type: DocumentType) -> Collection:
        """Get or create a collection for a document type.

        Args:
            doc_type: The document type.

        Returns:
            The ChromaDB collection.
        """
        if doc_type not in self._collections:
            collection_name = self._get_collection_name(doc_type)
            self._collections[doc_type] = self._client.get_or_create_collection(
                name=collection_name,
                metadata={"hnsw:space": "l2"},  # L2 distance for normalized vectors
            )
        return self._collections[doc_type]

    def add_chunks(
        self,
        chunks: list[DocumentChunk],
        embeddings: list[np.ndarray],
        doc_type: DocumentType,
    ) -> int:
        """Add document chunks with embeddings to the appropriate collection.

        Args:
            chunks: List of document chunks to add.
            embeddings: List of embedding vectors (must match chunks length).
            doc_type: The document type determining which collection to use.

        Returns:
            Number of chunks added.

        Raises:
            VectorStoreError: If chunks and embeddings lengths don't match
                or if the document type is not supported.
        """
        if len(chunks) != len(embeddings):
            raise VectorStoreError(
                "Chunks and embeddings must have the same length",
                details=f"Got {len(chunks)} chunks and {len(embeddings)} embeddings.",
            )

        if not chunks:
            return 0

        collection = self._get_collection(doc_type)

        # Prepare data for ChromaDB
        ids = [chunk.chunk_id for chunk in chunks]
        documents = [chunk.content for chunk in chunks]
        embedding_lists = [emb.tolist() for emb in embeddings]

        # Build metadata for each chunk
        metadatas = []
        for chunk in chunks:
            metadata = {
                "source_document": chunk.source_document,
                "section_hierarchy": " > ".join(chunk.section_hierarchy),
                "chunk_index": chunk.chunk_index,
                "token_count": chunk.token_count,
                "document_type": doc_type.value,
            }
            # Include any additional metadata from the chunk
            if chunk.metadata:
                for key, value in chunk.metadata.items():
                    # ChromaDB metadata must be str, int, float, or bool
                    if isinstance(value, (str, int, float, bool)):
                        metadata[key] = value
                    elif isinstance(value, list):
                        # Convert lists to comma-separated strings
                        metadata[key] = ",".join(str(v) for v in value)
            metadatas.append(metadata)

        # Add to collection (upsert to handle duplicates)
        collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embedding_lists,
            metadatas=metadatas,
        )

        return len(chunks)

    def query(
        self,
        query_embedding: np.ndarray,
        doc_types: Optional[list[DocumentType]] = None,
        n_results: int = 5,
        where: Optional[dict] = None,
    ) -> list[QueryResult]:
        """Query the vector store for similar documents.

        Args:
            query_embedding: The query embedding vector.
            doc_types: Optional list of document types to search.
                If None, searches all collections.
            n_results: Maximum number of results per collection.
            where: Optional ChromaDB where clause for metadata filtering.

        Returns:
            List of QueryResult objects sorted by distance (most similar first).
        """
        # Determine which collections to search
        if doc_types is None:
            search_types = list(self.COLLECTIONS.keys())
        else:
            search_types = [dt for dt in doc_types if dt in self.COLLECTIONS]

        if not search_types:
            return []

        all_results: list[QueryResult] = []
        query_list = query_embedding.tolist()

        for doc_type in search_types:
            collection = self._get_collection(doc_type)

            # Skip empty collections
            if collection.count() == 0:
                continue

            # Build query kwargs
            query_kwargs = {
                "query_embeddings": [query_list],
                "n_results": min(n_results, collection.count()),
                "include": ["documents", "metadatas", "distances"],
            }

            if where:
                query_kwargs["where"] = where

            # Execute query
            try:
                results = collection.query(**query_kwargs)
            except Exception as e:
                raise VectorStoreError(
                    f"Query failed for collection {doc_type.value}",
                    details=str(e),
                )

            # Process results
            if results and results["ids"] and results["ids"][0]:
                for i, chunk_id in enumerate(results["ids"][0]):
                    metadata = results["metadatas"][0][i] if results["metadatas"] else {}

                    # Parse section hierarchy back from string
                    hierarchy_str = metadata.pop("section_hierarchy", "")
                    section_hierarchy = (
                        hierarchy_str.split(" > ") if hierarchy_str else []
                    )

                    all_results.append(
                        QueryResult(
                            chunk_id=chunk_id,
                            content=results["documents"][0][i],
                            source_document=metadata.pop("source_document", ""),
                            section_hierarchy=section_hierarchy,
                            distance=results["distances"][0][i],
                            metadata=metadata,
                        )
                    )

        # Sort by distance (ascending = most similar first)
        all_results.sort(key=lambda r: r.distance)

        # Return top n_results overall
        return all_results[:n_results]

    def get_stats(self) -> dict:
        """Get statistics about the vector store.

        Returns:
            Dictionary with collection statistics.
        """
        stats = {
            "total_chunks": 0,
            "collections": {},
        }

        for doc_type in self.COLLECTIONS.keys():
            collection_name = self._get_collection_name(doc_type)
            collection = self._get_collection(doc_type)
            count = collection.count()

            stats["collections"][doc_type.value] = {
                "name": collection_name,
                "count": count,
            }
            stats["total_chunks"] += count

        return stats

    def delete_collection(self, doc_type: DocumentType) -> bool:
        """Delete a collection for a document type.

        Args:
            doc_type: The document type whose collection to delete.

        Returns:
            True if collection was deleted, False if it didn't exist.
        """
        collection_name = self._get_collection_name(doc_type)

        try:
            self._client.delete_collection(collection_name)
            # Remove from cache
            self._collections.pop(doc_type, None)
            return True
        except ValueError:
            # Collection doesn't exist
            return False

    def clear(self) -> None:
        """Clear all collections (delete and recreate).

        Useful for testing and resetting the store.
        """
        for doc_type in list(self.COLLECTIONS.keys()):
            self.delete_collection(doc_type)
        self._collections.clear()

    def get_chunk_by_id(
        self, chunk_id: str, doc_type: Optional[DocumentType] = None
    ) -> Optional[QueryResult]:
        """Retrieve a specific chunk by its ID.

        Args:
            chunk_id: The chunk ID to retrieve.
            doc_type: Optional document type to narrow the search.
                If None, searches all collections.

        Returns:
            QueryResult if found, None otherwise.
        """
        search_types = [doc_type] if doc_type else list(self.COLLECTIONS.keys())

        for dt in search_types:
            if dt not in self.COLLECTIONS:
                continue

            collection = self._get_collection(dt)

            try:
                result = collection.get(
                    ids=[chunk_id],
                    include=["documents", "metadatas"],
                )

                if result["ids"]:
                    metadata = result["metadatas"][0] if result["metadatas"] else {}

                    # Parse section hierarchy
                    hierarchy_str = metadata.pop("section_hierarchy", "")
                    section_hierarchy = (
                        hierarchy_str.split(" > ") if hierarchy_str else []
                    )

                    return QueryResult(
                        chunk_id=chunk_id,
                        content=result["documents"][0],
                        source_document=metadata.pop("source_document", ""),
                        section_hierarchy=section_hierarchy,
                        distance=0.0,  # No distance for direct retrieval
                        metadata=metadata,
                    )
            except Exception:
                continue

        return None

```
