# Code: Ingestion

Document loading → chunking → embedding → ChromaDB storage. 512-token chunks with 50-token overlap, `all-mpnet-base-v2` embeddings.

- `loader.py` — reads source docs from disk.
- `chunker.py` — token-based chunking with overlap.
- `embedder.py` — sentence-transformer embedding.
- `metadata.py` — provenance metadata (DocumentType enum, source filename, chunk index).

---

## src/secreqgen/ingestion/loader.py (352 lines)

```python
"""Document loaders for various file formats.

Supports: .md, .pdf, .docx, .yaml/.yml
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import ClassVar

import yaml
from docx import Document as DocxDocument
from pypdf import PdfReader

from secreqgen.exceptions import IngestionError


@dataclass
class LoadedDocument:
    """A document loaded from disk with its content and metadata."""

    source_path: Path
    content: str
    format: str
    metadata: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Convert source_path to Path if string."""
        if isinstance(self.source_path, str):
            self.source_path = Path(self.source_path)


class BaseLoader(ABC):
    """Abstract base class for document loaders."""

    SUPPORTED_EXTENSIONS: ClassVar[list[str]] = []

    @abstractmethod
    def load(self, path: Path) -> LoadedDocument:
        """Load a document from the given path.

        Args:
            path: Path to the document file.

        Returns:
            LoadedDocument with content and metadata.

        Raises:
            IngestionError: If the file cannot be loaded.
        """
        pass

    @classmethod
    def supports(cls, path: Path) -> bool:
        """Check if this loader supports the given file extension."""
        return path.suffix.lower() in cls.SUPPORTED_EXTENSIONS


class MarkdownLoader(BaseLoader):
    """Loader for Markdown (.md) files."""

    SUPPORTED_EXTENSIONS: ClassVar[list[str]] = [".md", ".markdown"]

    def load(self, path: Path) -> LoadedDocument:
        """Load a markdown file as plain text."""
        try:
            content = path.read_text(encoding="utf-8")
            return LoadedDocument(
                source_path=path,
                content=content,
                format="markdown",
                metadata={
                    "filename": path.name,
                    "size_bytes": path.stat().st_size,
                },
            )
        except Exception as e:
            raise IngestionError(
                f"Failed to load markdown file: {path}",
                details=str(e),
            ) from e


class PDFLoader(BaseLoader):
    """Loader for PDF (.pdf) files.

    Preserves page markers in the extracted text.
    """

    SUPPORTED_EXTENSIONS: ClassVar[list[str]] = [".pdf"]

    def load(self, path: Path) -> LoadedDocument:
        """Load a PDF file, extracting text with page markers."""
        try:
            reader = PdfReader(path)
            pages: list[str] = []

            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append(f"[Page {i}]\n{text}")

            content = "\n\n".join(pages)

            return LoadedDocument(
                source_path=path,
                content=content,
                format="pdf",
                metadata={
                    "filename": path.name,
                    "size_bytes": path.stat().st_size,
                    "page_count": len(reader.pages),
                },
            )
        except Exception as e:
            raise IngestionError(
                f"Failed to load PDF file: {path}",
                details=str(e),
            ) from e


class DocxLoader(BaseLoader):
    """Loader for Word (.docx) files.

    Converts document structure to markdown-style headers.
    """

    SUPPORTED_EXTENSIONS: ClassVar[list[str]] = [".docx"]

    # Mapping of Word heading styles to markdown levels
    HEADING_MAP: ClassVar[dict[str, str]] = {
        "Heading 1": "#",
        "Heading 2": "##",
        "Heading 3": "###",
        "Heading 4": "####",
        "Heading 5": "#####",
        "Heading 6": "######",
        "Title": "#",
    }

    def load(self, path: Path) -> LoadedDocument:
        """Load a DOCX file, converting headings to markdown format."""
        try:
            doc = DocxDocument(path)
            paragraphs: list[str] = []

            for para in doc.paragraphs:
                text = para.text.strip()
                if not text:
                    continue

                # Check if it's a heading style
                style_name = para.style.name if para.style else None
                if style_name and style_name in self.HEADING_MAP:
                    prefix = self.HEADING_MAP[style_name]
                    paragraphs.append(f"{prefix} {text}")
                else:
                    paragraphs.append(text)

            content = "\n\n".join(paragraphs)

            return LoadedDocument(
                source_path=path,
                content=content,
                format="docx",
                metadata={
                    "filename": path.name,
                    "size_bytes": path.stat().st_size,
                    "paragraph_count": len(doc.paragraphs),
                },
            )
        except Exception as e:
            raise IngestionError(
                f"Failed to load DOCX file: {path}",
                details=str(e),
            ) from e


class YAMLLoader(BaseLoader):
    """Loader for YAML (.yaml, .yml) files.

    Used primarily for system context files.
    Stores both raw content and parsed data.
    """

    SUPPORTED_EXTENSIONS: ClassVar[list[str]] = [".yaml", ".yml"]

    def load(self, path: Path) -> LoadedDocument:
        """Load a YAML file, preserving raw content and parsing data."""
        try:
            raw_content = path.read_text(encoding="utf-8")

            # Parse YAML to validate and extract structure
            parsed_data = yaml.safe_load(raw_content)

            return LoadedDocument(
                source_path=path,
                content=raw_content,
                format="yaml",
                metadata={
                    "filename": path.name,
                    "size_bytes": path.stat().st_size,
                    "parsed_data": parsed_data,
                    "is_system_context": self._is_system_context(parsed_data),
                },
            )
        except yaml.YAMLError as e:
            raise IngestionError(
                f"Invalid YAML syntax in file: {path}",
                details=str(e),
            ) from e
        except Exception as e:
            raise IngestionError(
                f"Failed to load YAML file: {path}",
                details=str(e),
            ) from e

    def _is_system_context(self, data: dict | None) -> bool:
        """Check if the YAML file appears to be a system context file."""
        if not isinstance(data, dict):
            return False
        # System context files typically have these top-level keys
        context_keys = {"system", "application", "project", "context"}
        return bool(context_keys & set(data.keys()))


class DocumentLoaderRegistry:
    """Registry that routes documents to appropriate loaders based on file extension."""

    def __init__(self) -> None:
        """Initialize the registry with default loaders."""
        self._loaders: list[BaseLoader] = [
            MarkdownLoader(),
            PDFLoader(),
            DocxLoader(),
            YAMLLoader(),
        ]

    def register_loader(self, loader: BaseLoader) -> None:
        """Register a custom loader.

        Args:
            loader: A loader instance to add to the registry.
        """
        self._loaders.insert(0, loader)  # Custom loaders take priority

    def get_loader(self, path: Path) -> BaseLoader:
        """Get the appropriate loader for a file.

        Args:
            path: Path to the file.

        Returns:
            A loader that can handle the file.

        Raises:
            IngestionError: If no loader supports the file format.
        """
        for loader in self._loaders:
            if loader.supports(path):
                return loader

        supported = []
        for loader in self._loaders:
            supported.extend(loader.SUPPORTED_EXTENSIONS)

        raise IngestionError(
            f"Unsupported file format: {path.suffix}",
            details=f"Supported formats: {', '.join(sorted(set(supported)))}",
        )

    def load(self, path: Path) -> LoadedDocument:
        """Load a document using the appropriate loader.

        Args:
            path: Path to the document file.

        Returns:
            LoadedDocument with content and metadata.

        Raises:
            IngestionError: If the file cannot be loaded or format is unsupported.
        """
        if not path.exists():
            raise IngestionError(f"File not found: {path}")

        if not path.is_file():
            raise IngestionError(f"Path is not a file: {path}")

        loader = self.get_loader(path)
        return loader.load(path)

    def load_directory(
        self,
        directory: Path,
        recursive: bool = True,
    ) -> list[LoadedDocument]:
        """Load all supported documents from a directory.

        Args:
            directory: Path to the directory.
            recursive: If True, search subdirectories.

        Returns:
            List of loaded documents.

        Raises:
            IngestionError: If the directory doesn't exist.
        """
        if not directory.exists():
            raise IngestionError(f"Directory not found: {directory}")

        if not directory.is_dir():
            raise IngestionError(f"Path is not a directory: {directory}")

        documents: list[LoadedDocument] = []
        errors: list[str] = []

        # Collect all supported extensions
        supported_extensions = set()
        for loader in self._loaders:
            supported_extensions.update(loader.SUPPORTED_EXTENSIONS)

        # Find all matching files
        pattern = "**/*" if recursive else "*"
        for file_path in directory.glob(pattern):
            if not file_path.is_file():
                continue
            if file_path.suffix.lower() not in supported_extensions:
                continue

            try:
                doc = self.load(file_path)
                documents.append(doc)
            except IngestionError as e:
                errors.append(str(e))

        if errors and not documents:
            raise IngestionError(
                "Failed to load any documents from directory",
                details="\n".join(errors),
            )

        return documents

    @property
    def supported_formats(self) -> list[str]:
        """Get list of all supported file extensions."""
        extensions = set()
        for loader in self._loaders:
            extensions.update(loader.SUPPORTED_EXTENSIONS)
        return sorted(extensions)

```

---

## src/secreqgen/ingestion/chunker.py (661 lines)

```python
"""Architecture-aware document chunking.

Chunks documents while respecting structure (markdown headers) and
preserving section hierarchy for better retrieval context.
"""

import hashlib
import re
from dataclasses import dataclass, field
import tiktoken

from secreqgen.ingestion.loader import LoadedDocument


@dataclass
class DocumentChunk:
    """A chunk of a document with context metadata."""

    chunk_id: str
    content: str
    source_document: str
    section_hierarchy: list[str]
    chunk_index: int
    token_count: int
    metadata: dict = field(default_factory=dict)

    def __post_init__(self) -> None:
        """Ensure section_hierarchy is a list."""
        if self.section_hierarchy is None:
            self.section_hierarchy = []


@dataclass
class Section:
    """Represents a section in a markdown document."""

    title: str
    level: int  # 1 for #, 2 for ##, etc.
    content: str
    hierarchy: list[str]


class ArchitectureAwareChunker:
    """Chunks documents while preserving structure and hierarchy.

    Key behaviors:
    - Respects markdown header boundaries (won't split mid-section if possible)
    - Preserves section hierarchy for retrieval context
    - Uses tiktoken for accurate token counting
    - Applies overlap between chunks for retrieval coherence
    - Treats YAML files as single chunks (system context)
    - PDF files are chunked by page markers
    """

    # Regex to match markdown headers
    HEADER_PATTERN = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)

    # Regex to match PDF page markers from PDFLoader: [Page X]
    PAGE_MARKER_PATTERN = re.compile(r"^\[Page\s+(\d+)\]$", re.MULTILINE)

    def __init__(
        self,
        max_chunk_tokens: int = 512,
        overlap_tokens: int = 50,
        encoding_name: str = "cl100k_base",
    ) -> None:
        """Initialize the chunker.

        Args:
            max_chunk_tokens: Maximum tokens per chunk (default 512).
            overlap_tokens: Tokens to overlap between chunks (default 50).
            encoding_name: Tiktoken encoding name (default cl100k_base for GPT-4).
        """
        self.max_chunk_tokens = max_chunk_tokens
        self.overlap_tokens = overlap_tokens
        self._encoding = tiktoken.get_encoding(encoding_name)

    def count_tokens(self, text: str) -> int:
        """Count tokens in text using tiktoken.

        Args:
            text: The text to count tokens for.

        Returns:
            Number of tokens.
        """
        return len(self._encoding.encode(text))

    def chunk_document(self, document: LoadedDocument) -> list[DocumentChunk]:
        """Chunk a document into pieces suitable for embedding.

        Routes to format-specific chunking strategies:
        - YAML: Single chunk (system context)
        - PDF: Page-based chunking
        - Markdown/DOCX: Header-based chunking

        Args:
            document: The loaded document to chunk.

        Returns:
            List of DocumentChunk objects.
        """
        # Handle empty content
        if not document.content or not document.content.strip():
            return []

        # Route by format
        if document.format == "yaml":
            # YAML files are treated as single chunks (system context)
            return self._chunk_yaml(document)
        elif document.format == "pdf":
            # PDF files use page-based chunking
            return self._chunk_pdf(document)
        else:
            # Markdown and DOCX use header-based chunking
            # (DocxLoader converts Word headings to markdown format)
            return self._chunk_markdown(document)

    def _chunk_yaml(self, document: LoadedDocument) -> list[DocumentChunk]:
        """Chunk a YAML document as a single chunk.

        YAML files (typically system context) should stay intact.

        Args:
            document: The loaded YAML document.

        Returns:
            List with a single DocumentChunk, or empty if no content.
        """
        return self._create_single_chunk(document)

    def _chunk_markdown(self, document: LoadedDocument) -> list[DocumentChunk]:
        """Chunk a markdown or DOCX document using header-based structure.

        Args:
            document: The loaded document (markdown or docx format).

        Returns:
            List of DocumentChunk objects.
        """
        # Parse markdown structure
        sections = self._parse_markdown_structure(document.content)

        # If no sections found, treat entire document as one section
        if not sections:
            sections = [
                Section(
                    title="",
                    level=0,
                    content=document.content,
                    hierarchy=[],
                )
            ]

        # Chunk each section
        chunks: list[DocumentChunk] = []
        chunk_index = 0

        for section in sections:
            section_chunks = self._chunk_section(
                section=section,
                source_path=str(document.source_path),
                start_index=chunk_index,
            )
            chunks.extend(section_chunks)
            chunk_index += len(section_chunks)

        return chunks

    def _chunk_pdf(self, document: LoadedDocument) -> list[DocumentChunk]:
        """Chunk a PDF document using page-based structure.

        PDFLoader outputs content with [Page X] markers. This method:
        1. Splits content by page markers
        2. Creates chunks per page (or splits large pages)
        3. Preserves page number in hierarchy and metadata

        Args:
            document: The loaded PDF document.

        Returns:
            List of DocumentChunk objects.
        """
        source_path = str(document.source_path)
        content = document.content

        # Parse pages from content
        pages = self._parse_pdf_pages(content)

        if not pages:
            # No page markers found, fall back to simple paragraph chunking
            return self._chunk_markdown(document)

        chunks: list[DocumentChunk] = []
        chunk_index = 0

        for page_num, page_content in pages:
            page_chunks = self._chunk_pdf_page(
                page_num=page_num,
                page_content=page_content,
                source_path=source_path,
                start_index=chunk_index,
                total_pages=document.metadata.get("page_count", len(pages)),
            )
            chunks.extend(page_chunks)
            chunk_index += len(page_chunks)

        return chunks

    def _parse_pdf_pages(self, content: str) -> list[tuple[int, str]]:
        """Parse PDF content into pages based on [Page X] markers.

        Args:
            content: PDF content with page markers.

        Returns:
            List of (page_number, page_content) tuples.
        """
        pages: list[tuple[int, str]] = []

        # Find all page markers
        markers = list(self.PAGE_MARKER_PATTERN.finditer(content))

        if not markers:
            return []

        # Extract content for each page
        for i, match in enumerate(markers):
            page_num = int(match.group(1))
            start = match.end()

            # Content goes until next marker or end of document
            if i + 1 < len(markers):
                end = markers[i + 1].start()
            else:
                end = len(content)

            page_content = content[start:end].strip()

            if page_content:
                pages.append((page_num, page_content))

        return pages

    def _chunk_pdf_page(
        self,
        page_num: int,
        page_content: str,
        source_path: str,
        start_index: int,
        total_pages: int,
    ) -> list[DocumentChunk]:
        """Chunk a single PDF page.

        If the page fits in max_tokens, returns a single chunk.
        Otherwise, splits at paragraph boundaries.

        Args:
            page_num: The page number.
            page_content: Content of the page.
            source_path: Path to source document.
            start_index: Starting chunk index.
            total_pages: Total pages in document (for metadata).

        Returns:
            List of DocumentChunk objects for this page.
        """
        hierarchy = [f"Page {page_num}"]
        hierarchy_prefix = self._format_hierarchy_prefix(hierarchy)
        full_content = hierarchy_prefix + page_content

        token_count = self.count_tokens(full_content)

        # If page fits in one chunk, return it
        if token_count <= self.max_chunk_tokens:
            chunk_id = self._generate_chunk_id(source_path, start_index)
            return [
                DocumentChunk(
                    chunk_id=chunk_id,
                    content=full_content,
                    source_document=source_path,
                    section_hierarchy=hierarchy,
                    chunk_index=start_index,
                    token_count=token_count,
                    metadata={
                        "page_number": page_num,
                        "total_pages": total_pages,
                        "format": "pdf",
                    },
                )
            ]

        # Page too large, split using Section mechanism
        section = Section(
            title=f"Page {page_num}",
            level=1,
            content=page_content,
            hierarchy=hierarchy,
        )

        chunks = self._split_large_section(
            section=section,
            source_path=source_path,
            start_index=start_index,
        )

        # Add PDF-specific metadata to each chunk
        for chunk in chunks:
            chunk.metadata["page_number"] = page_num
            chunk.metadata["total_pages"] = total_pages
            chunk.metadata["format"] = "pdf"

        return chunks

    def _create_single_chunk(self, document: LoadedDocument) -> list[DocumentChunk]:
        """Create a single chunk from an entire document.

        Used for YAML files and small documents.
        """
        content = document.content.strip()
        if not content:
            return []

        chunk_id = self._generate_chunk_id(str(document.source_path), 0)

        return [
            DocumentChunk(
                chunk_id=chunk_id,
                content=content,
                source_document=str(document.source_path),
                section_hierarchy=[],
                chunk_index=0,
                token_count=self.count_tokens(content),
                metadata={
                    "format": document.format,
                    "is_complete_document": True,
                    **document.metadata,
                },
            )
        ]

    def _parse_markdown_structure(self, content: str) -> list[Section]:
        """Parse markdown content into sections based on headers.

        Args:
            content: Markdown content to parse.

        Returns:
            List of Section objects with hierarchy information.
        """
        sections: list[Section] = []
        hierarchy: list[str] = []  # Current hierarchy stack

        # Find all headers and their positions
        headers: list[tuple[int, int, str, int]] = []  # (start, end, title, level)

        for match in self.HEADER_PATTERN.finditer(content):
            level = len(match.group(1))  # Number of # symbols
            title = match.group(2).strip()
            headers.append((match.start(), match.end(), title, level))

        if not headers:
            # No headers found, return empty (caller will handle)
            return []

        # Process content before first header (if any)
        if headers[0][0] > 0:
            preamble = content[: headers[0][0]].strip()
            if preamble:
                sections.append(
                    Section(
                        title="",
                        level=0,
                        content=preamble,
                        hierarchy=[],
                    )
                )

        # Process each header and its content
        for i, (start, end, title, level) in enumerate(headers):
            # Update hierarchy for this level
            # Truncate hierarchy to parent level, then add current title
            hierarchy = hierarchy[: level - 1]
            hierarchy.append(title)

            # Get content until next header or end of document
            if i + 1 < len(headers):
                next_start = headers[i + 1][0]
                section_content = content[end:next_start].strip()
            else:
                section_content = content[end:].strip()

            # Only add section if it has content
            if section_content:
                sections.append(
                    Section(
                        title=title,
                        level=level,
                        content=section_content,
                        hierarchy=hierarchy.copy(),
                    )
                )

        return sections

    def _chunk_section(
        self,
        section: Section,
        source_path: str,
        start_index: int,
    ) -> list[DocumentChunk]:
        """Chunk a single section, splitting if necessary.

        Args:
            section: The section to chunk.
            source_path: Path to source document.
            start_index: Starting chunk index.

        Returns:
            List of DocumentChunk objects for this section.
        """
        # Prepend hierarchy to content for embedding context
        hierarchy_prefix = self._format_hierarchy_prefix(section.hierarchy)
        full_content = hierarchy_prefix + section.content if hierarchy_prefix else section.content

        token_count = self.count_tokens(full_content)

        # If section fits in one chunk, return it
        if token_count <= self.max_chunk_tokens:
            chunk_id = self._generate_chunk_id(source_path, start_index)
            return [
                DocumentChunk(
                    chunk_id=chunk_id,
                    content=full_content,
                    source_document=source_path,
                    section_hierarchy=section.hierarchy,
                    chunk_index=start_index,
                    token_count=token_count,
                    metadata={"section_title": section.title, "section_level": section.level},
                )
            ]

        # Section too large, split with overlap
        return self._split_large_section(
            section=section,
            source_path=source_path,
            start_index=start_index,
        )

    def _split_large_section(
        self,
        section: Section,
        source_path: str,
        start_index: int,
    ) -> list[DocumentChunk]:
        """Split a large section into multiple chunks with overlap.

        Splits at paragraph boundaries when possible.

        Args:
            section: The section to split.
            source_path: Path to source document.
            start_index: Starting chunk index.

        Returns:
            List of DocumentChunk objects.
        """
        hierarchy_prefix = self._format_hierarchy_prefix(section.hierarchy)
        prefix_tokens = self.count_tokens(hierarchy_prefix) if hierarchy_prefix else 0

        # Split content into paragraphs
        paragraphs = self._split_into_paragraphs(section.content)

        # Flatten large paragraphs into smaller parts
        all_parts: list[str] = []
        for para in paragraphs:
            para_tokens = self.count_tokens(para)
            if para_tokens > self.max_chunk_tokens - prefix_tokens:
                # Split large paragraph
                all_parts.extend(self._split_large_paragraph(para))
            else:
                all_parts.append(para)

        chunks: list[DocumentChunk] = []
        current_chunk_parts: list[str] = []
        current_tokens = prefix_tokens

        for part in all_parts:
            part_tokens = self.count_tokens(part)

            # Check if adding this part would exceed limit
            if current_tokens + part_tokens > self.max_chunk_tokens:
                # Save current chunk if we have content
                if current_chunk_parts:
                    chunk_content = hierarchy_prefix + "\n\n".join(current_chunk_parts)
                    chunk_id = self._generate_chunk_id(source_path, start_index + len(chunks))

                    chunks.append(
                        DocumentChunk(
                            chunk_id=chunk_id,
                            content=chunk_content.strip(),
                            source_document=source_path,
                            section_hierarchy=section.hierarchy,
                            chunk_index=start_index + len(chunks),
                            token_count=self.count_tokens(chunk_content),
                            metadata={
                                "section_title": section.title,
                                "section_level": section.level,
                                "is_split": True,
                                "split_part": len(chunks) + 1,
                            },
                        )
                    )

                    # Prepare overlap for next chunk
                    overlap_text = self._get_overlap_text(current_chunk_parts)
                    current_chunk_parts = [overlap_text] if overlap_text else []
                    current_tokens = (
                        prefix_tokens + self.count_tokens(overlap_text)
                        if overlap_text
                        else prefix_tokens
                    )

            # Add the part to current chunk
            current_chunk_parts.append(part)
            current_tokens += part_tokens

        # Don't forget the last chunk
        if current_chunk_parts:
            chunk_content = hierarchy_prefix + "\n\n".join(current_chunk_parts)
            chunk_id = self._generate_chunk_id(source_path, start_index + len(chunks))

            chunks.append(
                DocumentChunk(
                    chunk_id=chunk_id,
                    content=chunk_content.strip(),
                    source_document=source_path,
                    section_hierarchy=section.hierarchy,
                    chunk_index=start_index + len(chunks),
                    token_count=self.count_tokens(chunk_content),
                    metadata={
                        "section_title": section.title,
                        "section_level": section.level,
                        "is_split": len(chunks) > 0,
                        "split_part": len(chunks) + 1 if len(chunks) > 0 else None,
                    },
                )
            )

        return chunks

    def _split_into_paragraphs(self, text: str) -> list[str]:
        """Split text into paragraphs.

        Args:
            text: Text to split.

        Returns:
            List of paragraph strings.
        """
        # Split on double newlines (paragraph breaks)
        paragraphs = re.split(r"\n\n+", text)
        # Filter empty and strip whitespace
        return [p.strip() for p in paragraphs if p.strip()]

    def _split_large_paragraph(self, paragraph: str) -> list[str]:
        """Split a paragraph that's too large into smaller pieces.

        Tries to split at sentence boundaries first.

        Args:
            paragraph: The paragraph to split.

        Returns:
            List of smaller text pieces.
        """
        # Try splitting by sentences first
        sentences = re.split(r"(?<=[.!?])\s+", paragraph)

        if len(sentences) > 1:
            return sentences

        # If single long sentence, split by words
        words = paragraph.split()
        target_words = self.max_chunk_tokens // 2  # Rough estimate: 1 token ≈ 0.75 words

        parts = []
        for i in range(0, len(words), target_words):
            part = " ".join(words[i : i + target_words])
            parts.append(part)

        return parts

    def _get_overlap_text(self, parts: list[str]) -> str:
        """Get overlap text from the end of a chunk.

        Args:
            parts: List of paragraph parts in current chunk.

        Returns:
            Text to use as overlap for next chunk.
        """
        if not parts:
            return ""

        # Take from the last parts until we have enough overlap tokens
        overlap_parts = []
        token_count = 0

        for part in reversed(parts):
            part_tokens = self.count_tokens(part)
            if token_count + part_tokens <= self.overlap_tokens:
                overlap_parts.insert(0, part)
                token_count += part_tokens
            else:
                # Take partial if needed
                words = part.split()
                partial = []
                for word in reversed(words):
                    word_tokens = self.count_tokens(" ".join([word] + partial))
                    if token_count + word_tokens <= self.overlap_tokens:
                        partial.insert(0, word)
                    else:
                        break
                if partial:
                    overlap_parts.insert(0, " ".join(partial))
                break

        return " ".join(overlap_parts)

    def _format_hierarchy_prefix(self, hierarchy: list[str]) -> str:
        """Format section hierarchy as a prefix for chunk content.

        This helps the embedding model understand the context.

        Args:
            hierarchy: List of section titles from root to current.

        Returns:
            Formatted prefix string, or empty string if no hierarchy.
        """
        if not hierarchy:
            return ""

        # Format as "Section: A > B > C\n\n"
        return f"Section: {' > '.join(hierarchy)}\n\n"

    def _generate_chunk_id(self, source_path: str, chunk_index: int) -> str:
        """Generate a deterministic chunk ID.

        Args:
            source_path: Path to source document.
            chunk_index: Index of this chunk.

        Returns:
            Unique chunk ID string.
        """
        # Create a hash from source + index for reproducibility
        content = f"{source_path}:{chunk_index}"
        hash_digest = hashlib.sha256(content.encode()).hexdigest()[:12]
        return f"chunk_{hash_digest}"

```

---

## src/secreqgen/ingestion/embedder.py (203 lines)

```python
"""Document embedding generation using sentence-transformers.

Generates dense vector embeddings for document chunks to enable
semantic similarity search in the vector store.
"""

from dataclasses import dataclass
from typing import Optional

import numpy as np
from sentence_transformers import SentenceTransformer

from secreqgen.ingestion.chunker import DocumentChunk


@dataclass
class EmbeddedChunk:
    """A document chunk with its embedding vector."""

    chunk: DocumentChunk
    embedding: np.ndarray

    def __post_init__(self) -> None:
        """Validate embedding is a numpy array."""
        if not isinstance(self.embedding, np.ndarray):
            raise TypeError("embedding must be a numpy ndarray")


class DocumentEmbedder:
    """Generates embeddings for document chunks using sentence-transformers.

    The embedder uses a pre-trained sentence transformer model to create
    dense vector representations of text. These embeddings capture semantic
    meaning and are used for similarity search in the vector store.

    Key behaviors:
    - Uses all-mpnet-base-v2 by default (768-dimensional embeddings)
    - Supports batch processing for efficiency
    - Chunks already include section hierarchy prefix from the chunker,
      so no additional preprocessing is needed
    - Thread-safe for concurrent embedding operations
    """

    def __init__(
        self,
        model_name: str = "all-mpnet-base-v2",
        device: str = "cpu",
        batch_size: int = 32,
    ) -> None:
        """Initialize the embedder.

        Args:
            model_name: Name of the sentence-transformers model to use.
                Default is "all-mpnet-base-v2" which produces 768-dim embeddings.
            device: Device to run the model on ("cpu", "cuda", "mps").
            batch_size: Number of texts to embed in a single batch.
        """
        self.model_name = model_name
        self.device = device
        self.batch_size = batch_size
        self._model: Optional[SentenceTransformer] = None

    @property
    def model(self) -> SentenceTransformer:
        """Lazy-load the model on first access.

        This delays the potentially expensive model loading until
        embeddings are actually needed.
        """
        if self._model is None:
            self._model = SentenceTransformer(self.model_name, device=self.device)
        return self._model

    @property
    def embedding_dimension(self) -> int:
        """Return the embedding dimension of the model."""
        return self.model.get_sentence_embedding_dimension()

    def embed_text(self, text: str) -> np.ndarray:
        """Generate an embedding for a single piece of text.

        Args:
            text: The text to embed.

        Returns:
            A numpy array containing the embedding vector.
        """
        # Handle empty text
        if not text or not text.strip():
            return np.zeros(self.embedding_dimension, dtype=np.float32)

        embedding = self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False,
        )
        return np.array(embedding, dtype=np.float32)

    def embed_texts(self, texts: list[str]) -> list[np.ndarray]:
        """Generate embeddings for multiple texts in batches.

        Args:
            texts: List of texts to embed.

        Returns:
            List of numpy arrays containing embedding vectors.
        """
        if not texts:
            return []

        # Handle case where all texts are empty
        non_empty_mask = [bool(t and t.strip()) for t in texts]
        non_empty_texts = [t for t, is_valid in zip(texts, non_empty_mask) if is_valid]

        if not non_empty_texts:
            # All texts are empty
            dim = self.embedding_dimension
            return [np.zeros(dim, dtype=np.float32) for _ in texts]

        # Embed non-empty texts in batches
        embeddings = self.model.encode(
            non_empty_texts,
            batch_size=self.batch_size,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=False,
        )

        # Reconstruct full list with zeros for empty texts
        result: list[np.ndarray] = []
        non_empty_idx = 0
        dim = self.embedding_dimension

        for is_valid in non_empty_mask:
            if is_valid:
                result.append(np.array(embeddings[non_empty_idx], dtype=np.float32))
                non_empty_idx += 1
            else:
                result.append(np.zeros(dim, dtype=np.float32))

        return result

    def embed_chunk(self, chunk: DocumentChunk) -> EmbeddedChunk:
        """Generate an embedding for a single document chunk.

        The chunk content already includes section hierarchy prefix
        (added by the chunker), which provides context for the embedding.

        Args:
            chunk: The document chunk to embed.

        Returns:
            An EmbeddedChunk containing the chunk and its embedding.
        """
        embedding = self.embed_text(chunk.content)
        return EmbeddedChunk(chunk=chunk, embedding=embedding)

    def embed_chunks(
        self, chunks: list[DocumentChunk]
    ) -> list[EmbeddedChunk]:
        """Generate embeddings for multiple document chunks.

        Processes chunks in batches for efficiency. The chunk content
        already includes section hierarchy prefix for better context.

        Args:
            chunks: List of document chunks to embed.

        Returns:
            List of EmbeddedChunk objects with embeddings.
        """
        if not chunks:
            return []

        # Extract texts from chunks
        texts = [chunk.content for chunk in chunks]

        # Embed all texts in batches
        embeddings = self.embed_texts(texts)

        # Pair chunks with their embeddings
        return [
            EmbeddedChunk(chunk=chunk, embedding=embedding)
            for chunk, embedding in zip(chunks, embeddings)
        ]

    def embed_chunks_with_arrays(
        self, chunks: list[DocumentChunk]
    ) -> list[tuple[DocumentChunk, np.ndarray]]:
        """Generate embeddings returning tuples instead of EmbeddedChunk objects.

        This method matches the signature in the phase specification
        for compatibility with existing code patterns.

        Args:
            chunks: List of document chunks to embed.

        Returns:
            List of (DocumentChunk, embedding) tuples.
        """
        embedded = self.embed_chunks(chunks)
        return [(e.chunk, e.embedding) for e in embedded]

```

---

## src/secreqgen/ingestion/metadata.py (560 lines)

```python
"""Metadata extraction for security documents.

Extracts document type, security domains, technologies, and compliance
frameworks from document content using keyword pattern matching.
"""

import re
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path


class DocumentType(str, Enum):
    """Type of security document."""

    POLICY = "policy"
    ARCHITECTURE = "architecture"
    STANDARD = "standard"
    SYSTEM_CONTEXT = "system_context"
    UNKNOWN = "unknown"


class SecurityDomain(str, Enum):
    """Security domain/category for requirements."""

    AUTHENTICATION = "authentication"
    AUTHORIZATION = "authorization"
    CRYPTOGRAPHY = "cryptography"
    INPUT_VALIDATION = "input_validation"
    SESSION_MANAGEMENT = "session_management"
    ERROR_HANDLING = "error_handling"
    DATA_PROTECTION = "data_protection"
    API_SECURITY = "api_security"
    FILE_HANDLING = "file_handling"
    CONFIGURATION = "configuration"
    LOGGING_MONITORING = "logging_monitoring"
    NETWORK_SECURITY = "network_security"
    SECURE_DEVELOPMENT = "secure_development"


class ComplianceFramework(str, Enum):
    """Compliance and security frameworks."""

    OWASP_ASVS = "owasp_asvs"
    GDPR = "gdpr"
    PCI_DSS = "pci_dss"
    HIPAA = "hipaa"
    SOC2 = "soc2"
    ISO27001 = "iso27001"
    NIST = "nist"
    CIS = "cis"


@dataclass
class DocumentMetadata:
    """Extracted metadata from a document or chunk."""

    document_type: DocumentType = DocumentType.UNKNOWN
    security_domains: list[SecurityDomain] = field(default_factory=list)
    technologies: list[str] = field(default_factory=list)
    compliance_frameworks: list[ComplianceFramework] = field(default_factory=list)
    domain_scores: dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> dict:
        """Convert to dictionary for storage in vector DB metadata."""
        return {
            "document_type": self.document_type.value,
            "security_domains": [d.value for d in self.security_domains],
            "technologies": self.technologies,
            "compliance_frameworks": [f.value for f in self.compliance_frameworks],
        }


class MetadataExtractor:
    """Extracts security-relevant metadata from document content.

    Uses keyword pattern matching to detect:
    - Document type (policy, architecture, standard, system_context)
    - Security domains (authentication, cryptography, etc.)
    - Technologies mentioned (AWS, Spring, PostgreSQL, etc.)
    - Compliance frameworks (GDPR, PCI-DSS, OWASP ASVS, etc.)
    """

    # Document type detection patterns
    # Format: (pattern, DocumentType, weight)
    DOCUMENT_TYPE_PATTERNS: list[tuple[str, DocumentType, int]] = [
        # Path-based patterns (higher weight)
        (r"/policies?/", DocumentType.POLICY, 10),
        (r"/arch(itecture)?/", DocumentType.ARCHITECTURE, 10),
        (r"/standards?/", DocumentType.STANDARD, 10),
        (r"system[_-]?context", DocumentType.SYSTEM_CONTEXT, 10),
        (r"context\.ya?ml$", DocumentType.SYSTEM_CONTEXT, 10),
        # Content-based patterns (lower weight)
        (r"\bsecurity\s+policy\b", DocumentType.POLICY, 5),
        (r"\bpolicy\s+document\b", DocumentType.POLICY, 5),
        (r"\bshall\b.*\bsecurity\b", DocumentType.POLICY, 3),
        (r"\bmust\b.*\bsecurity\b", DocumentType.POLICY, 3),
        (r"\barchitecture\s+diagram\b", DocumentType.ARCHITECTURE, 5),
        (r"\bsystem\s+architecture\b", DocumentType.ARCHITECTURE, 5),
        (r"\bcomponent\s+design\b", DocumentType.ARCHITECTURE, 4),
        (r"\bservice\s+layer\b", DocumentType.ARCHITECTURE, 3),
        (r"\bowasp\s+asvs\b", DocumentType.STANDARD, 5),
        (r"\bcwe-\d+\b", DocumentType.STANDARD, 4),
        (r"\bstandard\s+requirement\b", DocumentType.STANDARD, 4),
        (r"\bguideline\b", DocumentType.STANDARD, 2),
    ]

    # Security domain detection patterns
    # Format: (SecurityDomain, list of keyword patterns)
    SECURITY_DOMAIN_PATTERNS: dict[SecurityDomain, list[str]] = {
        SecurityDomain.AUTHENTICATION: [
            r"\bauth(entication|enticate)?\b",
            r"\blogin\b",
            r"\blogout\b",
            r"\bpassword\b",
            r"\bcredential\b",
            r"\bmfa\b",
            r"\b2fa\b",
            r"\bmulti[- ]?factor\b",
            r"\boauth\b",
            r"\bsaml\b",
            r"\bjwt\b",
            r"\boidc\b",
            r"\bsso\b",
            r"\bsingle\s+sign[- ]?on\b",
        ],
        SecurityDomain.AUTHORIZATION: [
            r"\bauthoriz(ation|e)\b",
            r"\bpermission\b",
            r"\brole\b",
            r"\brbac\b",
            r"\babac\b",
            r"\baccess\s+control\b",
            r"\bprivilege\b",
            r"\bacl\b",
            r"\bgrant\b",
            r"\bdeny\b",
        ],
        SecurityDomain.CRYPTOGRAPHY: [
            r"\bencrypt(ion)?\b",
            r"\bdecrypt(ion)?\b",
            r"\bhash(ing)?\b",
            r"\bcipher\b",
            r"\bssl\b",
            r"\btls\b",
            r"\bcertificate\b",
            r"\bprivate\s+key\b",
            r"\bpublic\s+key\b",
            r"\baes\b",
            r"\brsa\b",
            r"\bhmac\b",
            r"\bsalt(ing)?\b",
            r"\bkdf\b",
            r"\bargon2\b",
            r"\bbcrypt\b",
            r"\bscrypt\b",
        ],
        SecurityDomain.INPUT_VALIDATION: [
            r"\bvalidat(e|ion)\b",
            r"\bsanitiz(e|ation)\b",
            r"\binput\s+(validation|filtering)\b",
            r"\bxss\b",
            r"\bcross[- ]?site\s+scripting\b",
            r"\binjection\b",
            r"\bsql\s+injection\b",
            r"\bescape\b",
            r"\bwhitelist\b",
            r"\bblacklist\b",
            r"\ballowlist\b",
            r"\bdenylist\b",
        ],
        SecurityDomain.SESSION_MANAGEMENT: [
            r"\bsession\b",
            r"\bcookie\b",
            r"\btoken\b",
            r"\bexpir(e|ation|y)\b",
            r"\btimeout\b",
            r"\bidle\s+timeout\b",
            r"\brefresh\s+token\b",
        ],
        SecurityDomain.ERROR_HANDLING: [
            r"\berror\s+handl(e|ing)\b",
            r"\bexception\b",
            r"\bstack\s+trace\b",
            r"\berror\s+message\b",
            r"\bfail\s+secure\b",
            r"\bfail\s+safe\b",
        ],
        SecurityDomain.DATA_PROTECTION: [
            r"\bpii\b",
            r"\bpersonal(ly)?\s+(identifiable\s+)?information\b",
            r"\bsensitive\s+data\b",
            r"\bdata\s+protection\b",
            r"\bdata\s+privacy\b",
            r"\bdata\s+classification\b",
            r"\bmask(ing)?\b",
            r"\banonymiz(e|ation)\b",
            r"\bpseudonymiz(e|ation)\b",
            r"\bdata\s+retention\b",
            r"\bright\s+to\s+be\s+forgotten\b",
        ],
        SecurityDomain.API_SECURITY: [
            r"\bapi\s+security\b",
            r"\brest\s+api\b",
            r"\bgraphql\b",
            r"\bendpoint\b",
            r"\brate\s+limit(ing)?\b",
            r"\bthrottl(e|ing)\b",
            r"\bcors\b",
            r"\bapi\s+key\b",
            r"\bapi\s+gateway\b",
        ],
        SecurityDomain.FILE_HANDLING: [
            r"\bfile\s+upload\b",
            r"\bfile\s+download\b",
            r"\bpath\s+traversal\b",
            r"\bdirectory\s+traversal\b",
            r"\bfile\s+type\b",
            r"\bfile\s+extension\b",
            r"\bmime\s+type\b",
            r"\bmalware\b",
            r"\bantivirus\b",
        ],
        SecurityDomain.CONFIGURATION: [
            r"\bconfiguration\s+management\b",
            r"\bsecret\s+management\b",
            r"\benvironment\s+variable\b",
            r"\bconfig(uration)?\s+file\b",
            r"\bhardcoded\b",
            r"\bdefault\s+(password|credential)\b",
            r"\bsecurity\s+header\b",
        ],
        SecurityDomain.LOGGING_MONITORING: [
            r"\blog(ging)?\b",
            r"\baudit\s+(log|trail)\b",
            r"\bmonitor(ing)?\b",
            r"\balert(ing)?\b",
            r"\bsiem\b",
            r"\bintrusion\s+detection\b",
            r"\bids\b",
            r"\bips\b",
        ],
        SecurityDomain.NETWORK_SECURITY: [
            r"\bfirewall\b",
            r"\bnetwork\s+segmentation\b",
            r"\bvpn\b",
            r"\bdmz\b",
            r"\bwaf\b",
            r"\bweb\s+application\s+firewall\b",
            r"\bddos\b",
            r"\bload\s+balancer\b",
        ],
        SecurityDomain.SECURE_DEVELOPMENT: [
            r"\bsecure\s+(coding|development)\b",
            r"\bsast\b",
            r"\bdast\b",
            r"\bstatic\s+analysis\b",
            r"\bdynamic\s+analysis\b",
            r"\bpenetration\s+test(ing)?\b",
            r"\bvulnerability\s+scan\b",
            r"\bcode\s+review\b",
            r"\bthreat\s+model(ing)?\b",
        ],
    }

    # Technology detection patterns
    # Format: list of (pattern, normalized_name)
    TECHNOLOGY_PATTERNS: list[tuple[str, str]] = [
        # Cloud providers
        (r"\baws\b", "AWS"),
        (r"\bamazon\s+web\s+services\b", "AWS"),
        (r"\bazure\b", "Azure"),
        (r"\bgcp\b", "GCP"),
        (r"\bgoogle\s+cloud\b", "GCP"),
        # AWS services
        (r"\bs3\b", "AWS S3"),
        (r"\bec2\b", "AWS EC2"),
        (r"\blambda\b", "AWS Lambda"),
        (r"\brds\b", "AWS RDS"),
        (r"\biam\b", "AWS IAM"),
        (r"\bcognito\b", "AWS Cognito"),
        (r"\bkms\b", "AWS KMS"),
        # Auth providers
        (r"\bkeycloak\b", "Keycloak"),
        (r"\bauth0\b", "Auth0"),
        (r"\bokta\b", "Okta"),
        (r"\bldap\b", "LDAP"),
        (r"\bactive\s+directory\b", "Active Directory"),
        # Frameworks
        (r"\bspring\s*(boot|security|framework)?\b", "Spring"),
        (r"\bdjango\b", "Django"),
        (r"\bfastapi\b", "FastAPI"),
        (r"\bflask\b", "Flask"),
        (r"\bexpress(\.?js)?\b", "Express.js"),
        (r"\bnext(\.?js)?\b", "Next.js"),
        (r"\breact\b", "React"),
        (r"\bangular\b", "Angular"),
        (r"\bvue(\.?js)?\b", "Vue.js"),
        # Databases
        (r"\bpostgres(ql)?\b", "PostgreSQL"),
        (r"\bmysql\b", "MySQL"),
        (r"\bmongodb\b", "MongoDB"),
        (r"\bredis\b", "Redis"),
        (r"\belasticsearch\b", "Elasticsearch"),
        (r"\bdynamodb\b", "DynamoDB"),
        # Container/orchestration
        (r"\bdocker\b", "Docker"),
        (r"\bkubernetes\b", "Kubernetes"),
        (r"\bk8s\b", "Kubernetes"),
        (r"\bhelm\b", "Helm"),
        # Security tools
        (r"\bsonarqube\b", "SonarQube"),
        (r"\bsnyk\b", "Snyk"),
        (r"\bveracode\b", "Veracode"),
        (r"\bcheckmarx\b", "Checkmarx"),
        (r"\bburp\s*suite\b", "Burp Suite"),
        (r"\bzap\b", "OWASP ZAP"),
    ]

    # Compliance framework detection patterns
    COMPLIANCE_PATTERNS: dict[ComplianceFramework, list[str]] = {
        ComplianceFramework.OWASP_ASVS: [
            r"\basvs\b",
            r"\bowasp\s+asvs\b",
            r"\bapplication\s+security\s+verification\s+standard\b",
            r"\bv\d+\.\d+\.\d+",  # Version pattern like V4.0.3
        ],
        ComplianceFramework.GDPR: [
            r"\bgdpr\b",
            r"\bgeneral\s+data\s+protection\s+regulation\b",
            r"\bdata\s+subject\s+rights?\b",
            r"\bright\s+to\s+erasure\b",
            r"\bdata\s+portability\b",
            r"\blegitimate\s+interest\b",
        ],
        ComplianceFramework.PCI_DSS: [
            r"\bpci[- ]?dss\b",
            r"\bpayment\s+card\s+industry\b",
            r"\bcardholder\s+data\b",
            r"\bpan\b",
            r"\bcvv\b",
        ],
        ComplianceFramework.HIPAA: [
            r"\bhipaa\b",
            r"\bphi\b",
            r"\bprotected\s+health\s+information\b",
            r"\bhitech\b",
            r"\bhealth\s+insurance\s+portability\b",
        ],
        ComplianceFramework.SOC2: [
            r"\bsoc\s*2\b",
            r"\bsoc2\b",
            r"\btrust\s+services?\s+criteria\b",
            r"\bservice\s+organization\s+control\b",
        ],
        ComplianceFramework.ISO27001: [
            r"\biso\s*27001\b",
            r"\biso27001\b",
            r"\bisms\b",
            r"\binformation\s+security\s+management\s+system\b",
        ],
        ComplianceFramework.NIST: [
            r"\bnist\b",
            r"\bnist\s+800[- ]\d+\b",
            r"\bnist\s+cybersecurity\s+framework\b",
            r"\bcsf\b",
        ],
        ComplianceFramework.CIS: [
            r"\bcis\s+benchmark\b",
            r"\bcis\s+controls?\b",
            r"\bcenter\s+for\s+internet\s+security\b",
        ],
    }

    def __init__(self) -> None:
        """Initialize the metadata extractor with compiled regex patterns."""
        # Pre-compile all patterns for performance
        self._doc_type_patterns = [
            (re.compile(pattern, re.IGNORECASE), doc_type, weight)
            for pattern, doc_type, weight in self.DOCUMENT_TYPE_PATTERNS
        ]

        self._domain_patterns = {
            domain: [re.compile(p, re.IGNORECASE) for p in patterns]
            for domain, patterns in self.SECURITY_DOMAIN_PATTERNS.items()
        }

        self._tech_patterns = [
            (re.compile(pattern, re.IGNORECASE), name)
            for pattern, name in self.TECHNOLOGY_PATTERNS
        ]

        self._compliance_patterns = {
            framework: [re.compile(p, re.IGNORECASE) for p in patterns]
            for framework, patterns in self.COMPLIANCE_PATTERNS.items()
        }

    def extract(self, content: str, source_path: str) -> DocumentMetadata:
        """Extract metadata from document content.

        Args:
            content: The document or chunk content.
            source_path: Path to the source document.

        Returns:
            DocumentMetadata with extracted information.
        """
        # Combine path and content for analysis
        full_text = f"{source_path}\n{content}"

        return DocumentMetadata(
            document_type=self._detect_document_type(source_path, content),
            security_domains=self._detect_security_domains(content),
            technologies=self._detect_technologies(content),
            compliance_frameworks=self._detect_compliance_frameworks(content),
            domain_scores=self._calculate_domain_scores(content),
        )

    def _detect_document_type(self, source_path: str, content: str) -> DocumentType:
        """Detect the document type from path and content.

        Args:
            source_path: Path to the source document.
            content: Document content.

        Returns:
            The detected DocumentType.
        """
        # Check for YAML system context first (based on file extension)
        path = Path(source_path)
        if path.suffix.lower() in [".yaml", ".yml"]:
            # Check if it looks like system context
            if self._is_system_context(content):
                return DocumentType.SYSTEM_CONTEXT

        # Score each document type
        type_scores: dict[DocumentType, int] = {t: 0 for t in DocumentType}

        # Check path patterns
        for pattern, doc_type, weight in self._doc_type_patterns:
            if pattern.search(source_path):
                type_scores[doc_type] += weight

        # Check content patterns
        for pattern, doc_type, weight in self._doc_type_patterns:
            matches = len(pattern.findall(content))
            if matches > 0:
                type_scores[doc_type] += weight * min(matches, 3)  # Cap at 3x

        # Return highest scoring type (excluding UNKNOWN)
        best_type = DocumentType.UNKNOWN
        best_score = 0

        for doc_type, score in type_scores.items():
            if doc_type != DocumentType.UNKNOWN and score > best_score:
                best_type = doc_type
                best_score = score

        return best_type

    def _is_system_context(self, content: str) -> bool:
        """Check if YAML content appears to be system context.

        Args:
            content: YAML content.

        Returns:
            True if it looks like system context.
        """
        context_indicators = [
            r"^system\s*:",
            r"^application\s*:",
            r"^project\s*:",
            r"^context\s*:",
            r"^architecture\s*:",
            r"^security\s*:",
            r"^compliance\s*:",
        ]
        for pattern in context_indicators:
            if re.search(pattern, content, re.MULTILINE | re.IGNORECASE):
                return True
        return False

    def _detect_security_domains(self, content: str) -> list[SecurityDomain]:
        """Detect security domains mentioned in content.

        Args:
            content: Document content.

        Returns:
            List of detected SecurityDomain values.
        """
        detected: list[SecurityDomain] = []

        for domain, patterns in self._domain_patterns.items():
            for pattern in patterns:
                if pattern.search(content):
                    detected.append(domain)
                    break  # Found this domain, move to next

        return detected

    def _calculate_domain_scores(self, content: str) -> dict[str, int]:
        """Calculate relevance scores for each security domain.

        Higher score = more mentions of related keywords.

        Args:
            content: Document content.

        Returns:
            Dict mapping domain names to scores.
        """
        scores: dict[str, int] = {}

        for domain, patterns in self._domain_patterns.items():
            score = 0
            for pattern in patterns:
                matches = len(pattern.findall(content))
                score += matches
            if score > 0:
                scores[domain.value] = score

        return scores

    def _detect_technologies(self, content: str) -> list[str]:
        """Detect technologies mentioned in content.

        Args:
            content: Document content.

        Returns:
            List of detected technology names (normalized).
        """
        detected: set[str] = set()

        for pattern, name in self._tech_patterns:
            if pattern.search(content):
                detected.add(name)

        return sorted(detected)

    def _detect_compliance_frameworks(self, content: str) -> list[ComplianceFramework]:
        """Detect compliance frameworks mentioned in content.

        Args:
            content: Document content.

        Returns:
            List of detected ComplianceFramework values.
        """
        detected: list[ComplianceFramework] = []

        for framework, patterns in self._compliance_patterns.items():
            for pattern in patterns:
                if pattern.search(content):
                    detected.append(framework)
                    break  # Found this framework, move to next

        return detected

```
