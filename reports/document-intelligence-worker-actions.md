# Document Intelligence, OCR, PDF/Table/Image, And Evidence Worker Actions

Batch completed: `2026-06-09T23:17:44Z`

This slice extends the document/RAG catalog with concrete document conversion,
OCR, page-geometry, table extraction, partitioning, managed document-AI, batch
processing, quality routing, and human-review actions.

## Sources

- docling-project/docling: https://github.com/docling-project/docling
- Docling documentation: https://docling-project.github.io/docling/
- microsoft/markitdown: https://github.com/microsoft/markitdown
- Apache Tika: https://tika.apache.org/
- Getting Started with Apache Tika: https://tika.apache.org/3.2.3/gettingstarted.html
- Tesseract User Manual: https://tesseract-ocr.github.io/tessdoc/
- OCRmyPDF documentation: https://ocrmypdf.readthedocs.io/en/latest/
- ocrmypdf/OCRmyPDF: https://github.com/ocrmypdf/OCRmyPDF
- PyMuPDF documentation: https://pymupdf.readthedocs.io/en/latest/
- jsvine/pdfplumber: https://github.com/jsvine/pdfplumber
- Camelot: PDF Table Extraction for Humans: https://camelot-py.readthedocs.io/en/master/
- tabula-py documentation: https://tabula-py.readthedocs.io/en/latest/
- Unstructured open source overview: https://docs.unstructured.io/open-source/introduction/overview
- Unstructured partitioning: https://docs.unstructured.io/open-source/core-functionality/partitioning
- PaddlePaddle/PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- EasyOCR: https://www.jaided.ai/easyocr/
- JaidedAI/EasyOCR: https://github.com/JaidedAI/EasyOCR
- What is Amazon Textract?: https://docs.aws.amazon.com/textract/latest/dg/what-is.html
- AnalyzeDocument: https://docs.aws.amazon.com/textract/latest/APIReference/API_AnalyzeDocument.html
- Document AI overview: https://docs.cloud.google.com/document-ai/docs/overview
- Process documents by using client libraries: https://docs.cloud.google.com/document-ai/docs/process-documents-client-libraries
- Azure Document Intelligence overview: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview?view=doc-intel-4.0.0
- Azure Document Intelligence layout model: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-layout?view=doc-intel-4.0.0

## New Actions

- `document.docling_multiformat_conversion_receipt` (50/50): Convert supported source files into Markdown, HTML, JSON, DoclingDocument, or other structured exports with format, hash, and pipeline receipts.
- `document.docling_layout_table_ocr_pipeline_review` (50/50): Review Docling page layout, reading order, table structure, OCR, formula/code/image classification, and VLM pipeline settings before export.
- `document.markitdown_office_to_markdown_receipt` (48/50): Convert Office-style and other files into Markdown with source type, attachment/media handling, output hash, and converter-version receipts.
- `document.tika_mime_metadata_text_extract_receipt` (49/50): Detect MIME type, parse metadata, extract text, language hints, embedded resources, and parser warnings using an Apache Tika-style boundary.
- `document.tika_server_batch_extract_worker` (47/50): Process batches of documents through a Tika-server-style extraction worker with size, timeout, parser, error, and output manifests.
- `document.email_msg_eml_attachment_parse_receipt` (48/50): Parse email documents and attachments with message headers, body parts, attachment hashes, embedded document manifests, and privacy review receipts.
- `document.tesseract_language_psm_ocr_receipt` (49/50): Run or review OCR with language packs, script hints, page segmentation mode, image preprocessing, confidence, and hOCR/text output receipts.
- `document.ocrmypdf_searchable_pdf_layer_receipt` (48/50): Add or validate an OCR text layer on scanned PDFs with deskew/clean policy, PDF/A status, page count, language, and output hash receipts.
- `document.pymupdf_page_text_block_geometry_pack` (50/50): Extract page text, blocks, words, rectangles, coordinates, reading-order hints, and page image references into a geometry-backed evidence pack.
- `document.pymupdf_embedded_file_image_extract_pack` (48/50): Extract embedded files, images, xref metadata, image masks, page links, and attachment hashes from PDFs and related documents.
- `document.pdfplumber_object_table_debug_receipt` (48/50): Extract and debug PDF chars, lines, rectangles, curves, text, table candidates, crop boxes, and visual debug images.
- `document.camelot_table_flavor_validation_receipt` (49/50): Validate PDF table extraction using lattice/stream-style settings, page ranges, parsing report, accuracy, whitespace, and exported table hashes.
- `document.tabula_area_template_table_receipt` (47/50): Extract PDF tables using page, area, lattice/stream, guess, template, and output-format parameters with a repeatable extraction receipt.
- `document.unstructured_partition_strategy_receipt` (49/50): Partition documents into typed elements with strategy, metadata, page numbers, element IDs, coordinates, and file-type receipts.
- `document.unstructured_chunk_element_lineage_receipt` (50/50): Chunk partitioned elements while preserving element IDs, parent/child lineage, page spans, metadata, overlap, and source handles.
- `document.paddleocr_multilingual_layout_receipt` (48/50): Run or review OCR/layout extraction for PDF or image documents with language, detector, recognizer, orientation, table/formula, and model-version receipts.
- `document.easyocr_script_language_receipt` (46/50): Run or review EasyOCR extraction with language list, script support, bounding boxes, text confidence, and image preprocessing receipts.
- `document.textract_analyze_document_block_graph_receipt` (48/50): Normalize Textract-style blocks for lines, words, forms, tables, signatures, queries, selection elements, geometry, relationships, confidence, and model version.
- `document.textract_query_human_loop_review_gate` (49/50): Gate document queries, query aliases, page scopes, confidence, human-loop activation, and review reasons before accepting extracted answers.
- `document.gcp_document_ai_processor_version_receipt` (48/50): Record Document AI processor type/version, location, schema, process method, page count, entity extraction, confidence, and provenance fields.
- `document.gcp_document_ai_batch_operation_receipt` (47/50): Track batch document processing operation IDs, input/output locations, shard counts, page counts, errors, retries, and completion status.
- `document.azure_layout_spans_tables_receipt` (48/50): Normalize Azure Document Intelligence layout output for paragraphs, spans, tables, selection marks, figures, pages, bounding regions, and confidence.
- `document.azure_custom_extraction_model_review` (47/50): Review custom document model ID, field schema, training/eval dataset, confidence thresholds, version, and promotion decision before use.
- `document.quality_scorecard_ocr_routing` (50/50): Score document quality using text layer presence, page count, scan/raster ratio, rotation, image resolution, encryption, corruption, and OCR necessity.
- `document.extraction_confidence_human_review_route` (50/50): Route low-confidence fields, missing required entities, conflicting table totals, signature ambiguity, and OCR uncertainty to human review.

## Highest-Fit Candidates

- `document.docling_layout_table_ocr_pipeline_review` - Docling Layout Table OCR Pipeline Review
- `document.docling_multiformat_conversion_receipt` - Docling Multiformat Conversion Receipt
- `document.extraction_confidence_human_review_route` - Document Extraction Confidence Human Review Route
- `document.pymupdf_page_text_block_geometry_pack` - PyMuPDF Page Text Block Geometry Pack
- `document.quality_scorecard_ocr_routing` - Document Quality Scorecard OCR Routing
- `document.unstructured_chunk_element_lineage_receipt` - Unstructured Chunk Element Lineage Receipt
- `document.camelot_table_flavor_validation_receipt` - Camelot Table Flavor Validation Receipt
- `document.tesseract_language_psm_ocr_receipt` - Tesseract Language PSM OCR Receipt
- `document.textract_query_human_loop_review_gate` - Textract Query Human Loop Review Gate
- `document.tika_mime_metadata_text_extract_receipt` - Tika MIME Metadata Text Extract Receipt
- `document.unstructured_partition_strategy_receipt` - Unstructured Partition Strategy Receipt
- `document.azure_layout_spans_tables_receipt` - Azure Document Intelligence Layout Spans Tables Receipt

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
