#!/usr/bin/env python3
"""Append Batch 25 document intelligence, OCR, PDF/table/image, and evidence actions."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
NOW = "2026-06-09T23:17:44Z"
BATCH = 25
SLICE = "document intelligence, multimodal extraction, OCR, PDF/table/image workers, and evidence-backed document processing actions"
NEXT_SLICE = "knowledge graph, entity resolution, reconciliation, source authority, and context-quality worker actions"

SCORE_FIELDS = [
    "frequency",
    "contract_clarity",
    "determinism",
    "token_savings",
    "runtime_portability",
    "evaluation_clarity",
    "safety_governance_need",
    "revenue_potential",
    "open_source_availability",
    "demoability",
]


def score(total: int) -> dict[str, int]:
    values = [5] * 10
    for i in range(max(0, 50 - total)):
        values[-1 - i] = 4
    return dict(zip(SCORE_FIELDS, values))


SOURCES = [
    ("docling.repo", "docling-project/docling", "https://github.com/docling-project/docling", "Docling", "Official Docling repository for document conversion, layout, table structure, OCR, VLM, and export features."),
    ("docling.docs", "Docling documentation", "https://docling-project.github.io/docling/", "Docling", "Official Docling documentation."),
    ("markitdown.repo", "microsoft/markitdown", "https://github.com/microsoft/markitdown", "Microsoft", "Official MarkItDown repository for converting files and Office documents to Markdown."),
    ("apache.tika", "Apache Tika", "https://tika.apache.org/", "Apache Software Foundation", "Official Apache Tika site for content detection, metadata, and text extraction."),
    ("apache.tika.getting_started", "Getting Started with Apache Tika", "https://tika.apache.org/3.2.3/gettingstarted.html", "Apache Software Foundation", "Official Apache Tika getting-started documentation."),
    ("tesseract.tessdoc", "Tesseract User Manual", "https://tesseract-ocr.github.io/tessdoc/", "Tesseract OCR", "Official Tesseract OCR documentation."),
    ("ocrmypdf.docs", "OCRmyPDF documentation", "https://ocrmypdf.readthedocs.io/en/latest/", "OCRmyPDF", "Official OCRmyPDF documentation."),
    ("ocrmypdf.repo", "ocrmypdf/OCRmyPDF", "https://github.com/ocrmypdf/OCRmyPDF", "OCRmyPDF", "Official OCRmyPDF repository."),
    ("pymupdf.docs", "PyMuPDF documentation", "https://pymupdf.readthedocs.io/en/latest/", "PyMuPDF", "Official PyMuPDF documentation for extraction, conversion, OCR, images, and geometry."),
    ("pdfplumber.repo", "jsvine/pdfplumber", "https://github.com/jsvine/pdfplumber", "pdfplumber", "Official pdfplumber repository for character, line, rectangle, text, and table extraction."),
    ("camelot.docs", "Camelot: PDF Table Extraction for Humans", "https://camelot-py.readthedocs.io/en/master/", "Camelot", "Official Camelot documentation for PDF table extraction."),
    ("tabula_py.docs", "tabula-py documentation", "https://tabula-py.readthedocs.io/en/latest/", "tabula-py", "Official tabula-py documentation for reading PDF tables into DataFrames."),
    ("unstructured.overview", "Unstructured open source overview", "https://docs.unstructured.io/open-source/introduction/overview", "Unstructured", "Official Unstructured open-source overview."),
    ("unstructured.partitioning", "Unstructured partitioning", "https://docs.unstructured.io/open-source/core-functionality/partitioning", "Unstructured", "Official Unstructured partitioning documentation."),
    ("paddleocr.repo", "PaddlePaddle/PaddleOCR", "https://github.com/PaddlePaddle/PaddleOCR", "PaddleOCR", "Official PaddleOCR repository for OCR and document parsing."),
    ("easyocr.home", "EasyOCR", "https://www.jaided.ai/easyocr/", "Jaided AI", "Official EasyOCR website."),
    ("easyocr.repo", "JaidedAI/EasyOCR", "https://github.com/JaidedAI/EasyOCR", "Jaided AI", "Official EasyOCR repository."),
    ("aws.textract.overview", "What is Amazon Textract?", "https://docs.aws.amazon.com/textract/latest/dg/what-is.html", "Amazon Web Services", "Official Amazon Textract overview."),
    ("aws.textract.analyze_document", "AnalyzeDocument", "https://docs.aws.amazon.com/textract/latest/APIReference/API_AnalyzeDocument.html", "Amazon Web Services", "Official Amazon Textract AnalyzeDocument API reference."),
    ("gcp.document_ai.overview", "Document AI overview", "https://docs.cloud.google.com/document-ai/docs/overview", "Google Cloud", "Official Google Cloud Document AI overview."),
    ("gcp.document_ai.process_documents", "Process documents by using client libraries", "https://docs.cloud.google.com/document-ai/docs/process-documents-client-libraries", "Google Cloud", "Official Google Cloud Document AI client-library quickstart."),
    ("azure.doc_intel.overview", "Azure Document Intelligence overview", "https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview?view=doc-intel-4.0.0", "Microsoft Learn", "Official Azure Document Intelligence overview."),
    ("azure.doc_intel.layout", "Azure Document Intelligence layout model", "https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-layout?view=doc-intel-4.0.0", "Microsoft Learn", "Official Azure Document Intelligence layout-model documentation."),
]

URLS = {sid: url for sid, _, url, _, _ in SOURCES}


def source_entries() -> list[dict[str, object]]:
    return [
        {
            "source_id": sid,
            "title": title,
            "url": url,
            "publisher": publisher,
            "source_type": "official_docs" if "github.com" not in url else "github_readme",
            "notes": notes,
        }
        for sid, title, url, publisher, notes in SOURCES
    ]


def contract(action_id: str, suffix: str) -> str:
    words = re.split(r"[._-]+", action_id)
    return "".join(word.capitalize() for word in words) + suffix + ".v1"


def action(
    action_id: str,
    display_name: str,
    category: str,
    one_liner: str,
    problem: str,
    runtime_classes: list[str],
    interfaces: list[str],
    success: list[str],
    forbidden: list[str],
    receipt_fields: list[str],
    openhubs: list[str],
    total_score: int,
    sources: list[str],
    deterministic: str,
    fallback: str,
    idempotency: str,
    retry: str = "retry_read_only_document_processing_with_same_source_hash_and_policy",
    dlq: str = "dead_letter_unsupported_or_unverifiable_document_after_retry_budget",
    implementations: list[str] | None = None,
    notes: str = "",
) -> dict[str, object]:
    return {
        "action_id": action_id,
        "display_name": display_name,
        "category": category,
        "one_liner": one_liner,
        "common_current_implementations": implementations or ["local_job", "queue_worker", "k8s_job"],
        "agent_problem_it_solves": problem,
        "input_contract": contract(action_id, "Request"),
        "output_contract": contract(action_id, "Receipt"),
        "runtime_classes": runtime_classes,
        "agent_interfaces": interfaces,
        "deterministic_first_path": deterministic,
        "fallback_path": fallback,
        "success_criteria": success,
        "idempotency_strategy": idempotency,
        "retry_strategy": retry,
        "dlq_strategy": dlq,
        "security_policy": {"secrets_required": False, "forbidden": forbidden},
        "receipt_fields": receipt_fields,
        "openhubs": openhubs,
        "scores": score(total_score),
        "teleon_fit_score": total_score,
        "source_urls": sources,
        "integration_status": "candidate_adapter",
        "notes": notes,
    }


DOCLING = [URLS["docling.repo"], URLS["docling.docs"]]
MARKDOWN_CONVERT = [URLS["markitdown.repo"], URLS["docling.repo"]]
TIKA = [URLS["apache.tika"], URLS["apache.tika.getting_started"]]
OCR = [URLS["tesseract.tessdoc"], URLS["ocrmypdf.docs"], URLS["ocrmypdf.repo"]]
PDF_GEOMETRY = [URLS["pymupdf.docs"], URLS["pdfplumber.repo"]]
TABLES = [URLS["camelot.docs"], URLS["tabula_py.docs"], URLS["pdfplumber.repo"], URLS["pymupdf.docs"]]
UNSTRUCTURED = [URLS["unstructured.overview"], URLS["unstructured.partitioning"]]
OPEN_OCR = [URLS["paddleocr.repo"], URLS["easyocr.home"], URLS["easyocr.repo"]]
TEXTRACT = [URLS["aws.textract.overview"], URLS["aws.textract.analyze_document"]]
GCP_DOC_AI = [URLS["gcp.document_ai.overview"], URLS["gcp.document_ai.process_documents"]]
AZURE_DOC_INTEL = [URLS["azure.doc_intel.overview"], URLS["azure.doc_intel.layout"]]


ACTIONS = [
    action("document.docling_multiformat_conversion_receipt", "Docling Multiformat Conversion Receipt", "document_conversion", "Convert supported source files into Markdown, HTML, JSON, DoclingDocument, or other structured exports with format, hash, and pipeline receipts.", "Agents need a reliable conversion boundary for PDFs, Office files, HTML, EPUB, email, image, audio, and other document formats before reasoning over content.", ["local_job", "queue_worker", "k8s_job", "cloud_function"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["input_hash_recorded", "format_detected", "export_format_recorded", "page_or_part_count_recorded", "conversion_status_recorded"], ["convert_private_document_without_scope", "drop_source_hash", "hide_conversion_errors"], ["source_hash", "format", "export_format", "output_hash", "pipeline_version"], ["OpenContextHub", "OpenReceiptHub", "OpenTemplatesHub", "OpenVerificationHub"], 50, DOCLING, "detect_format_then_convert_to_declared_structured_export_with_source_hash", "route_unsupported_or_low_confidence_format_to_human_review", "source_hash + converter_version + export_format"),
    action("document.docling_layout_table_ocr_pipeline_review", "Docling Layout Table OCR Pipeline Review", "document_decomposition", "Review Docling page layout, reading order, table structure, OCR, formula/code/image classification, and VLM pipeline settings before export.", "Document agents need layout and OCR provenance before trusting tables, headings, formulas, images, and reading order.", ["local_job", "queue_worker", "k8s_job", "gpu_worker"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["layout_model_recorded", "reading_order_recorded", "table_structure_recorded", "ocr_policy_recorded", "confidence_recorded"], ["claim_layout_without_model_receipt", "drop_low_confidence_regions", "mix_vlm_and_ocr_without_marker"], ["source_hash", "layout_model", "ocr_engine", "table_count", "confidence_summary"], ["OpenContextHub", "OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub"], 50, DOCLING, "collect_layout_table_ocr_and_vlm_pipeline_metadata_for_each_page", "route_low_confidence_or_conflicting_layout_to_review", "source_hash + page_set_hash + pipeline_config_hash"),
    action("document.markitdown_office_to_markdown_receipt", "MarkItDown Office To Markdown Receipt", "document_conversion", "Convert Office-style and other files into Markdown with source type, attachment/media handling, output hash, and converter-version receipts.", "Agents often need compact Markdown for LLM context but must know what converter produced it and what was lost.", ["local_job", "queue_worker", "cloud_function", "k8s_job"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["source_type_recorded", "markdown_hash_recorded", "media_handling_recorded", "converter_version_recorded", "loss_notes_recorded"], ["treat_markdown_as_original", "omit_embedded_media_manifest", "drop_conversion_warnings"], ["source_hash", "source_type", "markdown_hash", "media_count", "converter_version"], ["OpenCompressionHub", "OpenContextHub", "OpenReceiptHub", "OpenVerificationHub"], 48, MARKDOWN_CONVERT, "convert_file_to_markdown_and_record_lossy_conversion_manifest", "fallback_to_docling_or_tika_when_markdown_conversion_loses_structure", "source_hash + converter_version + markdown_options_hash"),
    action("document.tika_mime_metadata_text_extract_receipt", "Tika MIME Metadata Text Extract Receipt", "document_decomposition", "Detect MIME type, parse metadata, extract text, language hints, embedded resources, and parser warnings using an Apache Tika-style boundary.", "Agents need format and metadata receipts before ingesting unknown user-uploaded files.", ["local_job", "queue_worker", "k8s_job", "cloud_function"], ["MCP tool", "HTTP API", "CLI"], ["mime_type_recorded", "parser_recorded", "metadata_recorded", "text_hash_recorded", "warnings_recorded"], ["parse_untrusted_file_without_size_limit", "log_sensitive_metadata_values", "ignore_parser_warnings"], ["source_hash", "mime_type", "parser_name", "metadata_hash", "text_hash"], ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenVerificationHub"], 49, TIKA, "run_content_detection_then_metadata_and_text_extraction_with_parser_receipt", "route_unknown_mime_or_parser_warning_to_review", "source_hash + parser_version + mime_type"),
    action("document.tika_server_batch_extract_worker", "Tika Server Batch Extract Worker", "data_ingestion", "Process batches of documents through a Tika-server-style extraction worker with size, timeout, parser, error, and output manifests.", "Companies need a scalable document intake worker that separates extraction failures from downstream RAG or analytics.", ["queue_worker", "k8s_job", "cloud_run_job", "local_job"], ["HTTP API", "MCP tool", "queue command", "dashboard action"], ["batch_manifest_recorded", "size_limits_enforced", "timeout_recorded", "parser_errors_recorded", "dlq_status_recorded"], ["send_unbounded_file_batch", "hide_failed_document", "continue_after_timeout_without_receipt"], ["batch_id", "document_count", "success_count", "failure_count", "timeout_count"], ["OpenHarnessHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenHardeningHub"], 47, TIKA, "batch_extract_with_per_document_receipts_and_failure_manifest", "dead_letter_failed_or_timeout_documents_for_manual_triage", "batch_id + source_set_hash + parser_config_hash"),
    action("document.email_msg_eml_attachment_parse_receipt", "Email MSG EML Attachment Parse Receipt", "document_decomposition", "Parse email documents and attachments with message headers, body parts, attachment hashes, embedded document manifests, and privacy review receipts.", "Agents ingesting newsletters, support threads, contracts, invoices, and customer requests need message and attachment boundaries before converting email content into facts.", ["local_job", "queue_worker", "k8s_job"], ["MCP tool", "HTTP API", "CLI"], ["message_headers_recorded", "body_part_hashes_recorded", "attachment_manifest_recorded", "embedded_documents_recorded", "privacy_review_recorded"], ["index_private_email_without_scope", "drop_attachment_hash", "log_full_email_addresses_without_policy"], ["message_hash", "body_part_count", "attachment_count", "embedded_document_count", "decision"], ["OpenContextHub", "OpenReceiptHub", "OpenHardeningHub", "OpenReviewHub"], 48, DOCLING + TIKA, "parse_email_container_then_hash_body_parts_and_attachments_before_document_conversion", "route_private_or_attachment_heavy_email_to_review", "message_hash + attachment_manifest_hash + parser_version"),
    action("document.tesseract_language_psm_ocr_receipt", "Tesseract Language PSM OCR Receipt", "document_conversion", "Run or review OCR with language packs, script hints, page segmentation mode, image preprocessing, confidence, and hOCR/text output receipts.", "Agents need OCR settings and confidence evidence before relying on scanned-page text.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API"], ["language_recorded", "psm_recorded", "preprocessing_recorded", "confidence_recorded", "output_hash_recorded"], ["ocr_without_language_or_script_marker", "drop_low_confidence_text", "overwrite_original_scan"], ["image_hash", "language", "psm", "confidence_summary", "output_hash"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"], 49, OCR, "ocr_image_or_page_with_declared_language_psm_and_confidence_manifest", "route_low_confidence_or_unknown_script_to_review", "image_hash + language + psm + preprocessing_hash"),
    action("document.ocrmypdf_searchable_pdf_layer_receipt", "OCRmyPDF Searchable PDF Layer Receipt", "document_conversion", "Add or validate an OCR text layer on scanned PDFs with deskew/clean policy, PDF/A status, page count, language, and output hash receipts.", "Document workflows need searchable PDFs while preserving evidence that OCR was added rather than native text extracted.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API"], ["input_pdf_hash_recorded", "ocr_layer_status_recorded", "language_recorded", "pdfa_status_recorded", "output_pdf_hash_recorded"], ["replace_original_without_backup", "hide_ocr_layer_failure", "strip_metadata_without_policy"], ["input_hash", "output_hash", "page_count", "language", "pdfa_status"], ["OpenContextHub", "OpenReceiptHub", "OpenTemplatesHub", "OpenVerificationHub"], 48, OCR, "generate_searchable_pdf_with_ocr_layer_and_output_manifest", "route_encrypted_or_failed_ocr_pdf_to_review", "input_pdf_hash + ocr_options_hash + output_profile"),
    action("document.pymupdf_page_text_block_geometry_pack", "PyMuPDF Page Text Block Geometry Pack", "context_verification", "Extract page text, blocks, words, rectangles, coordinates, reading-order hints, and page image references into a geometry-backed evidence pack.", "Agents need page-coordinate receipts to cite, highlight, redact, reconcile, or visually inspect extracted claims.", ["local_job", "queue_worker", "k8s_job", "cloud_function"], ["MCP tool", "HTTP API", "CLI", "SDK"], ["page_count_recorded", "block_geometry_recorded", "word_geometry_recorded", "coordinate_system_recorded", "text_hash_recorded"], ["cite_without_page_coordinates", "drop_rotated_text_marker", "ignore_encrypted_pdf"], ["pdf_hash", "page_number", "block_count", "word_count", "coordinate_system"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"], 50, PDF_GEOMETRY, "extract_page_text_blocks_words_and_geometry_with_coordinate_manifest", "route_rotated_or_missing_text_pages_to_ocr_review", "pdf_hash + page_range + extraction_flags_hash"),
    action("document.pymupdf_embedded_file_image_extract_pack", "PyMuPDF Embedded File Image Extract Pack", "document_decomposition", "Extract embedded files, images, xref metadata, image masks, page links, and attachment hashes from PDFs and related documents.", "Agents need embedded-resource receipts before assuming a PDF's visible text is the whole document.", ["local_job", "queue_worker", "k8s_job"], ["MCP tool", "CLI", "HTTP API"], ["embedded_file_manifest_recorded", "image_manifest_recorded", "xref_recorded", "attachment_hashes_recorded", "link_manifest_recorded"], ["drop_embedded_files", "export_private_attachment_without_scope", "ignore_image_masks"], ["pdf_hash", "embedded_file_count", "image_count", "xref_count", "output_manifest_hash"], ["OpenContextHub", "OpenReceiptHub", "OpenReconciliationHub", "OpenHardeningHub"], 48, PDF_GEOMETRY, "extract_embedded_resources_images_links_and_xref_metadata_manifest", "route_private_embedded_resource_to_review", "pdf_hash + resource_manifest_hash"),
    action("document.pdfplumber_object_table_debug_receipt", "pdfplumber Object Table Debug Receipt", "structured_extraction", "Extract and debug PDF chars, lines, rectangles, curves, text, table candidates, crop boxes, and visual debug images.", "Agents need table and text extraction debugging evidence when PDFs have brittle layouts.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["char_objects_recorded", "line_rect_objects_recorded", "table_candidates_recorded", "debug_artifact_recorded", "crop_box_recorded"], ["accept_table_without_debug", "ignore_page_crop", "drop_char_level_evidence"], ["pdf_hash", "page_number", "char_count", "table_count", "debug_artifact_hash"], ["OpenHarnessHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReviewHub"], 48, [URLS["pdfplumber.repo"]], "extract_pdf_objects_and_table_debug_artifacts_for_target_pages", "route_ambiguous_table_to_human_review", "pdf_hash + page_range + table_settings_hash"),
    action("document.camelot_table_flavor_validation_receipt", "Camelot Table Flavor Validation Receipt", "structured_extraction", "Validate PDF table extraction using lattice/stream-style settings, page ranges, parsing report, accuracy, whitespace, and exported table hashes.", "Agents need table-quality receipts before using extracted cells for finance, compliance, research, or analytics.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API"], ["flavor_recorded", "page_range_recorded", "parsing_report_recorded", "accuracy_recorded", "table_hash_recorded"], ["use_low_accuracy_table_without_review", "drop_empty_cells_without_marker", "merge_tables_without_manifest"], ["pdf_hash", "page_range", "flavor", "accuracy", "table_hash"], ["OpenVerificationHub", "OpenReceiptHub", "OpenHarnessHub", "OpenReviewHub"], 49, TABLES, "extract_tables_with_declared_flavor_and_validate_parsing_report", "fallback_to_pdfplumber_tabula_or_human_review_on_low_accuracy", "pdf_hash + page_range + table_settings_hash"),
    action("document.tabula_area_template_table_receipt", "tabula-py Area Template Table Receipt", "structured_extraction", "Extract PDF tables using page, area, lattice/stream, guess, template, and output-format parameters with a repeatable extraction receipt.", "Agents need reproducible tabular extraction templates for recurring PDFs like statements, invoices, and reports.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API"], ["page_range_recorded", "area_template_recorded", "extraction_mode_recorded", "dataframe_shape_recorded", "output_hash_recorded"], ["use_unversioned_area_template", "accept_empty_dataframe", "drop_source_page_reference"], ["pdf_hash", "template_hash", "page_range", "row_count", "column_count"], ["OpenTemplatesHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"], 47, [URLS["tabula_py.docs"], URLS["camelot.docs"]], "apply_versioned_pdf_table_area_template_and_record_dataframe_receipt", "route_empty_or_schema_mismatch_table_to_review", "pdf_hash + template_hash + page_range"),
    action("document.unstructured_partition_strategy_receipt", "Unstructured Partition Strategy Receipt", "document_decomposition", "Partition documents into typed elements with strategy, metadata, page numbers, element IDs, coordinates, and file-type receipts.", "Agents need element-level document decomposition before chunking, indexing, summarizing, or extracting facts.", ["local_job", "queue_worker", "k8s_job", "cloud_function"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["partition_strategy_recorded", "element_types_recorded", "metadata_recorded", "page_numbers_recorded", "coordinates_recorded"], ["partition_without_source_metadata", "drop_page_numbers", "mix_strategies_without_marker"], ["source_hash", "strategy", "element_count", "metadata_hash", "coordinate_policy"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"], 49, UNSTRUCTURED, "partition_document_into_typed_elements_with_metadata_and_strategy_receipt", "fallback_to_hi_res_or_ocr_strategy_when_elements_missing", "source_hash + partition_strategy + library_version"),
    action("document.unstructured_chunk_element_lineage_receipt", "Unstructured Chunk Element Lineage Receipt", "rag_ingestion", "Chunk partitioned elements while preserving element IDs, parent/child lineage, page spans, metadata, overlap, and source handles.", "RAG agents need chunk lineage so generated answers can trace back to the exact document element and page span.", ["local_job", "queue_worker", "k8s_job"], ["MCP tool", "HTTP API", "CLI"], ["chunk_ids_recorded", "element_lineage_recorded", "page_span_recorded", "overlap_recorded", "source_handles_recorded"], ["chunk_without_lineage", "summarize_away_warnings", "lose_page_span"], ["source_hash", "chunk_count", "lineage_hash", "page_span_count", "chunk_policy_hash"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenStateHub"], 50, UNSTRUCTURED, "chunk_partitioned_elements_with_lineage_and_page_span_receipts", "route_orphan_chunk_or_missing_source_handle_to_review", "source_hash + partition_hash + chunk_policy_hash"),
    action("document.paddleocr_multilingual_layout_receipt", "PaddleOCR Multilingual Layout Receipt", "document_conversion", "Run or review OCR/layout extraction for PDF or image documents with language, detector, recognizer, orientation, table/formula, and model-version receipts.", "Agents need multilingual and layout-aware OCR receipts for scanned forms, screenshots, and non-English documents.", ["local_job", "queue_worker", "k8s_job", "gpu_worker"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["language_recorded", "detector_model_recorded", "recognizer_model_recorded", "orientation_recorded", "model_version_recorded"], ["ocr_unknown_language_without_review", "drop_orientation_marker", "hide_model_version"], ["image_or_pdf_hash", "language", "detector_model", "recognizer_model", "confidence_summary"], ["OpenContextHub", "OpenReceiptHub", "OpenHarnessHub", "OpenVerificationHub"], 48, [URLS["paddleocr.repo"]], "run_multilingual_ocr_layout_pipeline_with_model_and_confidence_manifest", "route_low_confidence_or_unsupported_script_to_review", "source_hash + language + model_version + preprocessing_hash"),
    action("document.easyocr_script_language_receipt", "EasyOCR Script Language Receipt", "document_conversion", "Run or review EasyOCR extraction with language list, script support, bounding boxes, text confidence, and image preprocessing receipts.", "Agents need lightweight OCR receipts for screenshots and images where language/script choices affect output quality.", ["local_job", "queue_worker", "k8s_job"], ["CLI", "MCP tool", "HTTP API", "SDK"], ["language_list_recorded", "bounding_boxes_recorded", "confidence_recorded", "preprocessing_recorded", "output_hash_recorded"], ["ocr_without_language_marker", "ignore_low_confidence_boxes", "drop_bounding_boxes"], ["image_hash", "languages", "box_count", "confidence_summary", "output_hash"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHarnessHub"], 46, [URLS["easyocr.home"], URLS["easyocr.repo"]], "ocr_image_with_language_list_bounding_boxes_and_confidence_receipt", "fallback_to_tesseract_or_paddleocr_when_confidence_low", "image_hash + language_set_hash + preprocessing_hash"),
    action("document.textract_analyze_document_block_graph_receipt", "Textract AnalyzeDocument Block Graph Receipt", "structured_extraction", "Normalize Textract-style blocks for lines, words, forms, tables, signatures, queries, selection elements, geometry, relationships, confidence, and model version.", "Agents need block-graph receipts when managed document APIs return structured extraction graphs.", ["cloud_function", "queue_worker", "k8s_job", "local_function"], ["HTTP API", "MCP tool", "SDK", "queue command"], ["feature_types_recorded", "block_graph_recorded", "geometry_recorded", "confidence_recorded", "model_version_recorded"], ["call_paid_api_without_approval", "drop_low_confidence_blocks", "ignore_document_size_limits"], ["document_hash", "feature_types", "block_count", "model_version", "confidence_summary"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"], 48, TEXTRACT, "normalize_document_analysis_blocks_relationships_geometry_and_confidence", "route_paid_or_low_confidence_analysis_to_review", "document_hash + feature_types_hash + model_version"),
    action("document.textract_query_human_loop_review_gate", "Textract Query Human Loop Review Gate", "human_approval_review", "Gate document queries, query aliases, page scopes, confidence, human-loop activation, and review reasons before accepting extracted answers.", "Document question-answer extraction needs human review when confidence, page scope, or query semantics are risky.", ["cloud_function", "durable_workflow", "human_review", "queue_worker"], ["HTTP API", "MCP tool", "dashboard action"], ["queries_recorded", "page_scope_recorded", "confidence_recorded", "human_loop_status_recorded", "review_reason_recorded"], ["accept_query_answer_without_confidence", "hide_human_loop_activation", "ask_query_outside_approved_scope"], ["document_hash", "query_hash", "page_scope", "confidence", "decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenHardeningHub"], 49, TEXTRACT, "evaluate_query_answer_confidence_and_human_loop_activation_receipts", "route_low_confidence_or_sensitive_query_to_human_review", "document_hash + query_hash + page_scope"),
    action("document.gcp_document_ai_processor_version_receipt", "Google Document AI Processor Version Receipt", "context_verification", "Record Document AI processor type/version, location, schema, process method, page count, entity extraction, confidence, and provenance fields.", "Agents need processor-version receipts before comparing managed document extraction outputs over time.", ["cloud_function", "queue_worker", "k8s_job", "local_function"], ["HTTP API", "MCP tool", "SDK"], ["processor_version_recorded", "location_recorded", "schema_recorded", "entity_confidence_recorded", "provenance_recorded"], ["call_paid_api_without_approval", "mix_processor_versions_without_marker", "drop_entity_confidence"], ["document_hash", "processor_id_hash", "processor_version", "entity_count", "confidence_summary"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenOptimizationHub"], 48, GCP_DOC_AI, "record_processor_version_schema_entities_confidence_and_provenance", "route_processor_version_change_or_low_confidence_to_review", "document_hash + processor_version + schema_hash"),
    action("document.gcp_document_ai_batch_operation_receipt", "Google Document AI Batch Operation Receipt", "workflow_orchestration", "Track batch document processing operation IDs, input/output locations, shard counts, page counts, errors, retries, and completion status.", "Large document corpora need durable batch receipts so failed pages do not disappear during ingestion.", ["queue_worker", "cloud_run_job", "k8s_job", "durable_workflow"], ["HTTP API", "MCP tool", "queue command", "dashboard action"], ["operation_id_recorded", "input_manifest_recorded", "output_manifest_recorded", "error_count_recorded", "completion_status_recorded"], ["hide_failed_pages", "overwrite_output_without_manifest", "process_unapproved_bucket"], ["operation_id", "input_manifest_hash", "output_manifest_hash", "page_count", "error_count"], ["OpenHarnessHub", "OpenReceiptHub", "OpenStateHub", "OpenVerificationHub"], 47, GCP_DOC_AI, "poll_batch_operation_and_record_per_document_output_and_error_manifest", "dead_letter_failed_documents_or_unapproved_locations", "operation_id + input_manifest_hash + processor_version"),
    action("document.azure_layout_spans_tables_receipt", "Azure Document Intelligence Layout Spans Tables Receipt", "structured_extraction", "Normalize Azure Document Intelligence layout output for paragraphs, spans, tables, selection marks, figures, pages, bounding regions, and confidence.", "Agents need layout/span receipts to cite extracted text, tables, and page regions from managed document intelligence services.", ["cloud_function", "queue_worker", "k8s_job", "local_function"], ["HTTP API", "MCP tool", "SDK"], ["paragraphs_recorded", "spans_recorded", "tables_recorded", "bounding_regions_recorded", "confidence_recorded"], ["call_paid_api_without_approval", "drop_span_offsets", "ignore_bounding_regions"], ["document_hash", "model_id", "page_count", "table_count", "span_count"], ["OpenContextHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"], 48, AZURE_DOC_INTEL, "normalize_layout_pages_spans_tables_figures_and_bounding_regions", "route_low_confidence_or_missing_span_offsets_to_review", "document_hash + model_id + api_version"),
    action("document.azure_custom_extraction_model_review", "Azure Custom Extraction Model Review", "benchmark_eval_harness", "Review custom document model ID, field schema, training/eval dataset, confidence thresholds, version, and promotion decision before use.", "Custom extraction models need evidence gates before they become production document capabilities.", ["cloud_function", "durable_workflow", "human_review", "k8s_job"], ["HTTP API", "MCP tool", "dashboard action"], ["model_id_recorded", "field_schema_recorded", "dataset_hash_recorded", "thresholds_recorded", "promotion_decision_recorded"], ["promote_custom_model_without_eval", "hide_field_confidence", "use_model_for_unapproved_document_type"], ["model_id", "schema_hash", "dataset_hash", "threshold_hash", "decision"], ["OpenBenchmarkHub", "OpenHarnessHub", "OpenReceiptHub", "OpenReviewHub"], 47, [URLS["azure.doc_intel.overview"], URLS["azure.doc_intel.layout"]], "compare_custom_extraction_model_outputs_to_eval_thresholds_and_schema", "route_failed_fields_or_document_type_mismatch_to_review", "model_id + schema_hash + dataset_hash"),
    action("document.quality_scorecard_ocr_routing", "Document Quality Scorecard OCR Routing", "data_validation", "Score document quality using text layer presence, page count, scan/raster ratio, rotation, image resolution, encryption, corruption, and OCR necessity.", "Agents need deterministic routing before choosing native text extraction, OCR, layout parsing, or human review.", ["local_function", "local_job", "queue_worker", "k8s_job"], ["MCP tool", "HTTP API", "CLI"], ["text_layer_status_recorded", "page_count_recorded", "image_resolution_recorded", "encryption_status_recorded", "route_decision_recorded"], ["process_encrypted_document_without_scope", "ocr_native_text_without_reason", "drop_corrupt_page_warning"], ["document_hash", "page_count", "quality_score", "ocr_required", "route_decision"], ["OpenVerificationHub", "OpenReceiptHub", "OpenOptimizationHub", "OpenHardeningHub"], 50, PDF_GEOMETRY + OCR + DOCLING, "inspect_document_quality_and_route_to_text_ocr_layout_or_review_path", "route_encrypted_corrupt_or_low_quality_document_to_human_review", "document_hash + quality_policy_hash"),
    action("document.extraction_confidence_human_review_route", "Document Extraction Confidence Human Review Route", "human_approval_review", "Route low-confidence fields, missing required entities, conflicting table totals, signature ambiguity, and OCR uncertainty to human review.", "Document workflows need a standard handoff when extraction evidence is insufficient for business action.", ["durable_workflow", "queue_worker", "human_review", "cloud_function"], ["MCP tool", "HTTP API", "dashboard action", "queue command"], ["confidence_threshold_recorded", "missing_fields_recorded", "conflict_checks_recorded", "review_packet_recorded", "decision_recorded"], ["auto_accept_low_confidence_field", "hide_conflicting_totals", "skip_review_for_signature_or_id"], ["document_hash", "field_count", "low_confidence_count", "conflict_count", "decision"], ["OpenReviewHub", "OpenReceiptHub", "OpenVerificationHub", "OpenReconciliationHub"], 50, TEXTRACT + GCP_DOC_AI + AZURE_DOC_INTEL + UNSTRUCTURED, "evaluate_confidence_required_fields_and_conflict_rules_then_route_review_packet", "hold_for_human_review_until_decision_receipt", "document_hash + extraction_schema_hash + threshold_policy_hash"),
]


QUARANTINE = [
    {
        "item": "document extraction output accepted as truth without source hash, page/region provenance, confidence, converter version, and review policy",
        "url": "https://docling-project.github.io/docling/",
        "reason": "Document parsers and OCR engines can misread layout, tables, text order, formulas, handwriting, or scanned pages.",
        "risk": "unsafe",
        "safe_alternative": "Use document conversion, layout, OCR, and confidence receipts with page-region provenance.",
    },
    {
        "item": "scanned, encrypted, corrupt, or image-only document routed directly to RAG without OCR quality score, text-layer check, and human-review fallback",
        "url": "https://ocrmypdf.readthedocs.io/en/latest/",
        "reason": "Bad document quality can silently create empty or misleading context chunks.",
        "risk": "unsafe",
        "safe_alternative": "Use document quality scorecards and OCR routing before indexing.",
    },
    {
        "item": "table extraction used for finance, compliance, or analytics without parsing report, cell provenance, confidence, and reconciliation checks",
        "url": "https://camelot-py.readthedocs.io/en/master/",
        "reason": "PDF table extraction is layout-sensitive and can shift cells, drop rows, or merge columns incorrectly.",
        "risk": "unsafe",
        "safe_alternative": "Use table flavor validation receipts and conflict review routes.",
    },
    {
        "item": "managed document AI service called on private or regulated documents without approval, data residency, retention, billing, and model-version receipts",
        "url": "https://docs.cloud.google.com/document-ai/docs/overview",
        "reason": "Cloud document services can create privacy, cost, residency, and versioning obligations.",
        "risk": "privacy",
        "safe_alternative": "Use local-first processing where possible and require managed-service processor receipts before cloud calls.",
    },
    {
        "item": "PII, IDs, signatures, tax, medical, legal, or financial document fields auto-accepted or mutated downstream without confidence thresholds and human review",
        "url": "https://docs.aws.amazon.com/textract/latest/APIReference/API_AnalyzeDocument.html",
        "reason": "Sensitive extracted fields can cause legal, financial, privacy, or customer harm when wrong.",
        "risk": "privacy",
        "safe_alternative": "Use extraction confidence human-review routes and field-level evidence packets.",
    },
]


def read_json(path: Path, default: object) -> object:
    return json.loads(path.read_text()) if path.exists() else default


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=False) + "\n")


def load_actions() -> list[dict[str, object]]:
    return [json.loads(line) for line in (ROOT / "catalog" / "capability-actions.jsonl").read_text().splitlines() if line.strip()]


def write_actions(actions: list[dict[str, object]]) -> None:
    (ROOT / "catalog" / "capability-actions.jsonl").write_text("\n".join(json.dumps(a, sort_keys=True) for a in actions) + "\n")
    with (ROOT / "catalog" / "capability-actions.csv").open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["action_id", "display_name", "category", "teleon_fit_score", "primary_runtime", "source_count"])
        writer.writeheader()
        for a in actions:
            writer.writerow(
                {
                    "action_id": a["action_id"],
                    "display_name": a["display_name"],
                    "category": a["category"],
                    "teleon_fit_score": a["teleon_fit_score"],
                    "primary_runtime": (a.get("runtime_classes") or [""])[0],
                    "source_count": len(a.get("source_urls") or []),
                }
            )


def update_sources() -> int:
    path = ROOT / "sources" / "sources.bib.json"
    data = read_json(path, {"schema": "common-capability-actions.sources.v1", "sources": []})
    existing = {s["source_id"] for s in data["sources"]}
    added = 0
    for src in source_entries():
        if src["source_id"] not in existing:
            data["sources"].append(src)
            existing.add(src["source_id"])
            added += 1
    write_json(path, data)

    notes = ROOT / "sources" / "source-notes.md"
    marker = "## Batch 25 - Document intelligence, OCR, PDF/table/image workers, and evidence-backed processing"
    text = notes.read_text() if notes.exists() else "# Source Notes\n"
    if marker not in text:
        rows = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
        notes.write_text(
            text.rstrip()
            + f"\n\n{marker}\n\n"
            + "Official sources used for document conversion, OCR, layout analysis, table extraction, partitioning, page geometry, managed document AI processors, and human-review routing.\n\n"
            + rows
            + "\n"
        )
    return added


def update_quarantine() -> int:
    path = ROOT / "catalog" / "quarantine.json"
    data = read_json(path, {"schema": "common-capability-actions.quarantine.v1", "items": []})
    existing = {item["item"] for item in data["items"]}
    added = 0
    for item in QUARANTINE:
        if item["item"] not in existing:
            data["items"].append(item)
            existing.add(item["item"])
            added += 1
    write_json(path, data)
    return added


def append_patterns(path: Path, schema: str, key: str, values: list[str]) -> None:
    data = read_json(path, {"schema": schema, key: []})
    existing = set(data.get(key, []))
    for value in values:
        if value not in existing:
            data.setdefault(key, []).append(value)
            existing.add(value)
    write_json(path, data)


def update_pattern_files() -> None:
    patterns = [
        "Docling multiformat conversion receipt",
        "Docling layout/table/OCR pipeline review",
        "MarkItDown Office-to-Markdown receipt",
        "Apache Tika MIME metadata text extraction receipt",
        "Tika Server batch extraction worker",
        "Email MSG/EML attachment parse receipt",
        "Tesseract language/PSM OCR receipt",
        "OCRmyPDF searchable PDF layer receipt",
        "PyMuPDF page text block geometry pack",
        "PyMuPDF embedded file and image extract pack",
        "pdfplumber object/table debug receipt",
        "Camelot table flavor validation receipt",
        "tabula-py area template table receipt",
        "Unstructured partition strategy receipt",
        "Unstructured chunk element lineage receipt",
        "PaddleOCR multilingual layout receipt",
        "EasyOCR script/language receipt",
        "Textract AnalyzeDocument block graph receipt",
        "Textract query human-loop review gate",
        "Google Document AI processor version receipt",
        "Google Document AI batch operation receipt",
        "Azure Document Intelligence layout spans/tables receipt",
        "Azure custom extraction model review",
        "Document quality scorecard OCR routing",
        "Document extraction confidence human review route",
    ]
    append_patterns(ROOT / "catalog" / "workflow-patterns.json", "common-capability-actions.workflow_patterns.v1", "patterns", ["document intake quality routing workflow", "OCR and layout fallback workflow", "document extraction human-review workflow", "batch document processor workflow"])
    append_patterns(ROOT / "catalog" / "cloud-function-patterns.json", "common-capability-actions.cloud_function_patterns.v1", "patterns", ["document conversion endpoint", "OCR routing endpoint", "document extraction confidence gate endpoint", "managed document AI receipt endpoint"])
    append_patterns(ROOT / "catalog" / "k8s-worker-patterns.json", "common-capability-actions.k8s_worker_patterns.v1", "patterns", ["batch OCR worker", "document conversion worker", "PDF table extraction worker", "document layout GPU worker", "document ingestion DLQ worker"])
    append_patterns(ROOT / "catalog" / "agent-tool-patterns.json", "common-capability-actions.agent_tool_patterns.v1", "patterns", patterns)
    append_patterns(ROOT / "catalog" / "llm-skill-patterns.json", "common-capability-actions.llm_skill_patterns.v1", "patterns", ["document evidence packet summarize", "document field extraction review", "table extraction reconciliation review", "OCR confidence triage"])
    write_json(
        ROOT / "catalog" / "document-intelligence-patterns.json",
        {"schema": "common-capability-actions.document_intelligence_patterns.v1", "patterns": patterns, "updated_at": NOW},
    )


def top_actions(actions: list[dict[str, object]], n: int, predicate=lambda a: True) -> list[dict[str, object]]:
    return sorted([a for a in actions if predicate(a)], key=lambda a: (-int(a["teleon_fit_score"]), str(a["action_id"])))[:n]


def write_top_reports(actions: list[dict[str, object]]) -> None:
    reports = ROOT / "reports"
    (reports / "top-50-capability-actions.md").write_text(
        "# Top 50 Capability Actions\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({a['teleon_fit_score']}/50)" for i, a in enumerate(top_actions(actions, 50), 1))
        + "\n"
    )
    (reports / "top-20-agent-tools.md").write_text(
        "# Top 20 Agent Tools\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['one_liner']}" for i, a in enumerate(top_actions(actions, 20, lambda a: "MCP tool" in a.get("agent_interfaces", []) or "HTTP API" in a.get("agent_interfaces", [])), 1))
        + "\n"
    )
    (reports / "top-20-quick-demos.md").write_text(
        "# Top 20 Quick Demos\n\n"
        + "\n".join(f"{i}. `{a['action_id']}` - {a['display_name']} ({', '.join(a.get('runtime_classes', [])[:3])})" for i, a in enumerate(top_actions(actions, 20, lambda a: "local_function" in a.get("runtime_classes", []) or "local_job" in a.get("runtime_classes", []) or "browser_worker" in a.get("runtime_classes", [])), 1))
        + "\n"
    )


def write_batch_report() -> None:
    source_lines = "\n".join(f"- {title}: {url}" for _, title, url, _, _ in SOURCES)
    action_lines = "\n".join(f"- `{a['action_id']}` ({a['teleon_fit_score']}/50): {a['one_liner']}" for a in ACTIONS)
    top_lines = "\n".join(f"- `{a['action_id']}` - {a['display_name']}" for a in top_actions(ACTIONS, 12))
    (ROOT / "reports" / "document-intelligence-worker-actions.md").write_text(
        f"""# Document Intelligence, OCR, PDF/Table/Image, And Evidence Worker Actions

Batch completed: `{NOW}`

This slice extends the document/RAG catalog with concrete document conversion,
OCR, page-geometry, table extraction, partitioning, managed document-AI, batch
processing, quality routing, and human-review actions.

## Sources

{source_lines}

## New Actions

{action_lines}

## Highest-Fit Candidates

{top_lines}

## Teleon Takeaways

- Document extraction output is evidence, not truth. Each field, table, chunk,
  page, and OCR result needs source hash, page/region provenance, confidence,
  converter/model version, and fallback/review policy.
- Local-first pipelines such as Docling, MarkItDown, Tika, Tesseract,
  OCRmyPDF, PyMuPDF, pdfplumber, Camelot, tabula-py, Unstructured, PaddleOCR,
  and EasyOCR are strong Teleon runtime candidates because they can run as
  local jobs, queue workers, K8s jobs, or GPU workers.
- Managed services such as Textract, Google Document AI, and Azure Document
  Intelligence should be modeled as optional runtime adapters with cost,
  privacy, data residency, model-version, and approval receipts.
- Tables, scanned PDFs, signatures, IDs, invoices, forms, and low-confidence
  fields need human-review routes before downstream mutation.

## Honest Gaps

- No package was installed and no document processor, OCR engine, cloud
  document API, model provider, browser, container, paid API, secret, or
  production document was executed or called.
- Public docs and READMEs were used as source context for candidate
  capability design, not as proof that any local extractor is installed or
  configured.
"""
    )


def write_quarantine_report() -> None:
    data = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    lines = ["# Quarantine Report", "", f"Current quarantine items: {len(data.get('items', []))}", ""]
    for item in data.get("items", []):
        lines.extend([f"## {item['item']}", "", f"- URL: {item.get('url', '')}", f"- Risk: {item.get('risk', '')}", f"- Reason: {item.get('reason', '')}", f"- Safe alternative: {item.get('safe_alternative', '')}", ""])
    (ROOT / "reports" / "quarantine-report.md").write_text("\n".join(lines))


def write_executive_summary(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    (ROOT / "reports" / "executive-summary.md").write_text(
        f"""# Executive Summary

Current status: twenty-five bounded research batches complete.

The catalog now contains {len(actions)} source-backed `CapabilityAction`
candidates, {quarantine_count} quarantine exclusions, and {source_count} source
registry entries.

Batch 25 added document intelligence, OCR, PDF/table/image, and evidence-backed
processing actions. High-fit additions include Docling conversion and layout
reviews, PyMuPDF page-geometry packs, Unstructured chunk lineage receipts,
document quality scorecards, and extraction confidence human-review routes.

Strategic finding:

Teleon should treat document processing as a chain of evidence-producing
capabilities. A stable CapabilityTask can swap local OCR, layout parsers,
table extractors, or managed document-AI processors only when source hash,
page/region provenance, confidence, model/converter version, quality routing,
and human-review evidence are preserved.

No packages were installed. No OCR engines, cloud document services, browsers,
containers, secrets, paid APIs, model providers, or production documents were
used by this batch.
"""
    )


def update_state(actions: list[dict[str, object]], quarantine_count: int, source_count: int) -> None:
    state_path = ROOT / ".agent" / "research-state.json"
    state = read_json(state_path, {})
    state["current_slice"] = SLICE
    state["last_batch_completed_at"] = NOW
    state["last_updated"] = NOW
    state["current_batch"] = BATCH
    state["catalog_entries"] = len(actions)
    state["capability_action_count"] = len(actions)
    state["source_count"] = source_count
    state["quarantine_count"] = quarantine_count
    state["next_slice"] = NEXT_SLICE
    state["batch_25"] = {
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": "reports/document-intelligence-worker-actions.md",
        "source_focus": [
            "Docling, MarkItDown, Apache Tika, Tesseract, OCRmyPDF, PyMuPDF, pdfplumber, Camelot, tabula-py, Unstructured, PaddleOCR, and EasyOCR",
            "Amazon Textract, Google Document AI, and Azure Document Intelligence as managed-service runtime adapters",
            "Document conversion, OCR, page geometry, table extraction, chunk lineage, quality routing, and human-review gates",
        ],
    }
    state["last_batch"] = {
        "batch": BATCH,
        "completed_at": NOW,
        "slice": SLICE,
        "new_actions": len(ACTIONS),
        "new_quarantine_items": len(QUARANTINE),
        "primary_report": state["batch_25"]["primary_report"],
        "source_focus": state["batch_25"]["source_focus"],
    }
    write_json(state_path, state)

    log_path = ROOT / ".agent" / "research-log.md"
    marker = "## Batch 25 - Document intelligence, OCR, PDF/table/image workers, and evidence-backed processing"
    text = log_path.read_text() if log_path.exists() else "# Research Log\n"
    if marker not in text:
        log_path.write_text(
            text.rstrip()
            + f"""

{marker}

Completed: `{NOW}`

Research slice: {SLICE}.

New actions added: {len(ACTIONS)}.

Existing actions improved:

- Updated `catalog/agent-tool-patterns.json`.
- Updated `catalog/llm-skill-patterns.json`.
- Updated `catalog/workflow-patterns.json`.
- Updated `catalog/cloud-function-patterns.json`.
- Updated `catalog/k8s-worker-patterns.json`.
- Added `catalog/document-intelligence-patterns.json`.
- Regenerated `reports/top-50-capability-actions.md`.
- Regenerated `reports/top-20-agent-tools.md`.
- Regenerated `reports/top-20-quick-demos.md`.
- Added `reports/document-intelligence-worker-actions.md`.
- Updated `reports/executive-summary.md`.
- Updated `reports/quarantine-report.md`.
- Updated `sources/sources.bib.json` and `sources/source-notes.md`.
- Updated `docs/architecture/common-capability-actions-loop-status.md`.

Quarantine items added: {len(QUARANTINE)}.

Top findings:

- Document processing should emit source hash, page/region provenance,
  confidence, converter/model version, and quality routing receipts.
- Table extraction needs parsing reports, cell provenance, schema checks, and
  human review for low confidence or conflicting totals.
- OCR needs language/script, preprocessing, page segmentation, confidence, and
  text-layer status receipts.
- Managed document-AI services should be optional adapters behind privacy,
  billing, retention, residency, model-version, and approval gates.

Current counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Honest gaps:

- No package, document processor, OCR engine, model provider, cloud document
  API, container, paid API, secret, or production document was called.

Next research slice: {NEXT_SLICE}.
"""
        )

    status_path = WORKSPACE / "docs" / "architecture" / "common-capability-actions-loop-status.md"
    status_text = status_path.read_text() if status_path.exists() else "# Common Capability Actions Loop Status\n"
    if "## Batch 25" not in status_text:
        status_path.write_text(
            status_text.rstrip()
            + f"""

## Batch 25

Completed document intelligence, multimodal extraction, OCR, PDF/table/image,
and evidence-backed document processing research.

Current side repo counts:

- CapabilityAction entries: `{len(actions)}`
- Quarantine items: `{quarantine_count}`
- Source registry entries: `{source_count}`

Primary report:

```text
/home/username/code_projects/common-capability-actions/reports/document-intelligence-worker-actions.md
```

New high-fit document candidates:

- `document.docling_multiformat_conversion_receipt`
- `document.docling_layout_table_ocr_pipeline_review`
- `document.pymupdf_page_text_block_geometry_pack`
- `document.unstructured_chunk_element_lineage_receipt`
- `document.quality_scorecard_ocr_routing`
- `document.extraction_confidence_human_review_route`
- `document.tesseract_language_psm_ocr_receipt`
- `document.camelot_table_flavor_validation_receipt`
- `document.textract_query_human_loop_review_gate`
- `document.tika_mime_metadata_text_extract_receipt`
- `document.email_msg_eml_attachment_parse_receipt`

Next recommended slice:

```text
{NEXT_SLICE}
```
"""
        )


def main() -> None:
    actions = load_actions()
    canonical = {a["action_id"]: a for a in ACTIONS}
    updated_existing = 0
    for index, existing in enumerate(actions):
        candidate = canonical.get(existing["action_id"])
        if candidate is not None and existing != candidate:
            actions[index] = candidate
            updated_existing += 1
    existing_ids = {a["action_id"] for a in actions}
    new_actions = [a for a in ACTIONS if a["action_id"] not in existing_ids]
    actions.extend(new_actions)
    write_actions(actions)

    source_added = update_sources()
    quarantine_added = update_quarantine()
    update_pattern_files()
    write_top_reports(actions)
    write_batch_report()
    write_quarantine_report()

    source_registry = read_json(ROOT / "sources" / "sources.bib.json", {"sources": []})
    quarantine = read_json(ROOT / "catalog" / "quarantine.json", {"items": []})
    source_count = len(source_registry.get("sources", []))
    quarantine_count = len(quarantine.get("items", []))
    update_state(actions, quarantine_count, source_count)
    write_executive_summary(actions, quarantine_count, source_count)

    print(
        json.dumps(
            {
                "batch": BATCH,
                "entries": len(actions),
                "sources": source_count,
                "quarantine": quarantine_count,
                "new_actions": len(new_actions),
                "updated_existing": updated_existing,
                "new_sources": source_added,
                "new_quarantine": quarantine_added,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
