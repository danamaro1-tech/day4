"""Upload validation rules and analyst-facing error mapping."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from enum import Enum


class ValidationSeverity(str, Enum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass
class ValidationIssue:
    code: str
    message: str
    severity: ValidationSeverity
    field_path: Optional[str] = None
    suggestion: Optional[str] = None


@dataclass
class ValidationResult:
    is_valid: bool
    issues: List[ValidationIssue] = field(default_factory=list)
    
    @property
    def errors(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == ValidationSeverity.ERROR]
    
    @property
    def warnings(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == ValidationSeverity.WARNING]


VALID_EXTENSIONS = {".md", ".json", ".csv", ".xlsx"}
MAX_FILE_SIZE_BYTES = 50 * 1024 * 1024  # 50 MB


def validate_upload(
    filename: str,
    content: bytes,
    content_type: Optional[str] = None,
) -> ValidationResult:
    """Validate an uploaded file before processing."""
    issues: List[ValidationIssue] = []
    
    ext_issue = _validate_extension(filename)
    if ext_issue:
        issues.append(ext_issue)
    
    size_issue = _validate_size(len(content))
    if size_issue:
        issues.append(size_issue)
    
    if not ext_issue:
        content_issues = _validate_content_structure(filename, content)
        issues.extend(content_issues)
    
    return ValidationResult(
        is_valid=len([i for i in issues if i.severity == ValidationSeverity.ERROR]) == 0,
        issues=issues,
    )


def _validate_extension(filename: str) -> Optional[ValidationIssue]:
    import os
    _, ext = os.path.splitext(filename.lower())
    
    if ext not in VALID_EXTENSIONS:
        return ValidationIssue(
            code="INVALID_EXTENSION",
            message=f"File extension '{ext}' is not supported.",
            severity=ValidationSeverity.ERROR,
            field_path="filename",
            suggestion=f"Supported formats: {', '.join(VALID_EXTENSIONS)}",
        )
    return None


def _validate_size(size_bytes: int) -> Optional[ValidationIssue]:
    if size_bytes > MAX_FILE_SIZE_BYTES:
        return ValidationIssue(
            code="FILE_TOO_LARGE",
            message=f"File size ({size_bytes / (1024*1024):.1f} MB) exceeds maximum allowed ({MAX_FILE_SIZE_BYTES / (1024*1024):.0f} MB).",
            severity=ValidationSeverity.ERROR,
            field_path="content",
            suggestion="Split the upload into smaller files or compress the content.",
        )
    return None


def _validate_content_structure(filename: str, content: bytes) -> List[ValidationIssue]:
    issues: List[ValidationIssue] = []
    
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        issues.append(ValidationIssue(
            code="ENCODING_ERROR",
            message="File must be UTF-8 encoded text.",
            severity=ValidationSeverity.ERROR,
            field_path="content",
        ))
        return issues
    
    if len(text.strip()) == 0:
        issues.append(ValidationIssue(
            code="EMPTY_FILE",
            message="Uploaded file is empty.",
            severity=ValidationSeverity.ERROR,
            field_path="content",
        ))
        return issues
    
    import os
    _, ext = os.path.splitext(filename.lower())
    
    if ext == ".md":
        if not any(marker in text for marker in ["#", "**", "- ", "Portefólio", "Portfolio"]):
            issues.append(ValidationIssue(
                code="MARKDOWN_STRUCTURE",
                message="Markdown file does not appear to contain structured portfolio content.",
                severity=ValidationSeverity.WARNING,
                field_path="content",
                suggestion="Ensure the file contains markdown headers and portfolio information.",
            ))
    
    return issues


def format_validation_summary(result: ValidationResult) -> Dict[str, Any]:
    """Format validation result for analyst display."""
    return {
        "status": "validated" if result.is_valid else "rejected",
        "warnings": [
            {"code": w.code, "message": w.message, "suggestion": w.suggestion}
            for w in result.warnings
        ],
        "errors": [
            {"code": e.code, "message": e.message, "field": e.field_path, "suggestion": e.suggestion}
            for e in result.errors
        ],
    }
