# Technical debt and known limitations

A cumulative register of known limitations, technical debt, risks and
improvement opportunities in `legal-rag`. It exists to plan a separate
improvement pass once the main framework is implemented. It is not a roadmap
(see [MASTER_PROMPT.md](MASTER_PROMPT.md)) and does not repeat the usage notes
in [README.md](README.md).

- **Baseline:** shared retrieval helpers extracted ahead of Phase 6 (a
  behaviour-preserving refactoring), written on top of commit `b97a1ac`.
  Previous baselines: Phase 5 on `89b58c7`; first version `910b522` (Phase 4B),
  2026-10-01.
- **Phases covered:** 1 (setup), 2 (ingestion and chunking), 3 (BM25),
  4A (retrieval evaluation), 4B (dense retrieval), 5 (hybrid retrieval). Later
  phases appear only as risks and questions to revisit.

## How to read an entry

**Kind** says how well an item is supported:

| Kind | Meaning |
|---|---|
| Confirmed | Verified in the current code, or reproduced. |
| Observed | Seen in an actual run, usually once and on synthetic data. Not a general conclusion. |
| Hypothesis | Plausible but not verified. Needs investigation before any fix. |
| Opportunity | A possible improvement. Not a defect; adopt only with evidence. |
| Risk | A question to answer when a later phase is built. |

**Priority:** *critical* = produces wrong or unsafe results now; *high* = blocks
valid conclusions or a coming phase; *medium* = should be fixed in the
improvement pass; *low* = minor, cosmetic or rarely triggered. No item is
currently rated critical.

**Status:** open, investigating, planned, resolved, or deferred.

No retrieval-quality claim in this file is backed by a benchmark, because none
exists yet (TD-015). Items that depend on measured quality say so.

Evidence comes from the code, from the test suite, or from runs made during
development. Unless an entry names a test, its observations were recorded in
the phase reports and are not asserted by the test suite.

## Index

| ID | Title | Area | Kind | Priority | Status |
|---|---|---|---|---|---|
| TD-001 | No OCR for scanned PDFs | Ingestion | Confirmed | Medium | Deferred |
| TD-002 | Ingestion never run on real legal documents | Ingestion | Confirmed | High | Open |
| TD-003 | Structure detection is heuristic and narrow | Chunking | Confirmed | Medium | Open |
| TD-004 | Chunks carry no document title; metadata only via sidecars | Chunking | Confirmed | Medium | Open |
| TD-005 | IDs and file hashes depend on line endings | Ingestion, evaluation | Confirmed | Medium | Open |
| TD-006 | Ingestion CLI crashes on some file names when output is piped | Ingestion | Confirmed | Low | Open |
| TD-007 | Effect of chunking choices on retrieval is unmeasured | Chunking | Hypothesis | Low | Open |
| TD-008 | DOCX and non-UTF-8 text are not supported | Ingestion | Confirmed | Low | Deferred |
| TD-009 | PyMuPDF is AGPL-licensed | Ingestion | Confirmed | Low | Open |
| TD-010 | No stemming, abbreviation or synonym matching | BM25 | Confirmed | Medium | Open |
| TD-011 | Structural tokens have known gaps | BM25 | Confirmed | Low | Open |
| TD-012 | Positive IDF overrides a private method of `rank-bm25` | BM25 | Confirmed | Low | Open |
| TD-013 | Indexes are rebuilt per run; cost at scale is unmeasured | BM25, dense | Hypothesis | Low | Open |
| TD-014 | Document title is not searchable | BM25 | Confirmed | Low | Open |
| TD-015 | No curated legal benchmark | Evaluation | Confirmed | High | Open |
| TD-016 | Judgments are tied to chunk IDs, with no migration | Evaluation | Confirmed | Medium | Open |
| TD-017 | Recall comparison is skewed by result counts | Evaluation | Observed | Medium | Open |
| TD-018 | No significance testing; unjudged chunks count as misses | Evaluation | Confirmed | Medium | Open |
| TD-019 | Reports do not record library versions or model revision | Evaluation | Confirmed | Medium | Open |
| TD-020 | Short cross-language queries can miss | Dense | Observed | Medium | Open |
| TD-021 | Similarity scores are closely bunched | Dense | Observed | Medium | Open |
| TD-022 | Silent truncation at 512 tokens | Dense, chunking | Confirmed | Medium | Open |
| TD-023 | The embedding model is not legally validated | Dense | Confirmed | Medium | Open |
| TD-024 | Dense retrieval ignores structural metadata | Dense | Opportunity | Low | Open |
| TD-025 | Input prefixes are chosen by a name heuristic | Dense | Confirmed | Low | Open |
| TD-026 | No relevance cut-off | Dense | Confirmed | Medium | Open |
| TD-027 | Cache key does not cover model revision or library version | Embedding cache | Confirmed | Medium | Open |
| TD-028 | Model revision is not pinned | Model identity | Confirmed | Medium | Open |
| TD-029 | Cache files are never cleaned up | Embedding cache | Confirmed | Low | Open |
| TD-030 | Dense and hybrid modules import a private helper | Coupling | Confirmed | Low | Resolved |
| TD-031 | Logic is duplicated across retrievers and CLIs | Coupling | Confirmed | Low | Open |
| TD-032 | Evaluation depends on the ingestion module | Coupling | Confirmed | Low | Open |
| TD-033 | Most settings are defined but unused | Configuration | Confirmed | Low | Open |
| TD-034 | Layout differs from the spec; no packaging | Project structure | Confirmed | Low | Open |
| TD-035 | Only direct dependencies are pinned | Environment | Confirmed | Medium | Open |
| TD-036 | No CI; tested on one platform only | Environment | Confirmed | Medium | Open |
| TD-037 | The real model is exercised only by opt-in tests | Testing | Confirmed | Medium | Open |
| TD-038 | Behind HTTPS inspection, model downloads fail and cached loads are slow | Environment | Observed | Low | Open |
| TD-039 | Heavy environment and slow first import | Environment | Observed | Low | Open |
| TD-040 | Hybrid retrieval: fusion and comparison questions | Hybrid | Risk | High | Resolved |
| TD-041 | Reranking: real model runs; suitability and input limits unverified | Reranking | Risk | Medium | Open |
| TD-042 | Generation: token budget, citations and provenance | Generation (future) | Risk | Medium | Open |
| TD-043 | Abstention thresholds need calibrated scores | Abstention (future) | Risk | High | Open |
| TD-044 | Temporal filtering has no data to work on | Abstention (future) | Confirmed | Medium | Open |
| TD-045 | Privacy and untrusted text in generation | Generation (future) | Risk | High | Open |
| TD-046 | Okapi IDF scored real matches zero or negative | BM25 | Confirmed | High | Resolved |
| TD-047 | Search output could crash on characters the console cannot show | Search CLIs | Confirmed | Low | Resolved |
| TD-048 | A unit test attempted a real model download | Testing | Confirmed | Medium | Resolved |
| TD-049 | RRF parameters are untuned defaults | Hybrid | Confirmed | Medium | Open |
| TD-050 | RRF ignores score magnitude | Hybrid | Confirmed | Low | Open |
| TD-051 | The fused score is not a calibrated confidence | Hybrid | Confirmed | Medium | Open |
| TD-052 | "Found by both" always wins, and small corpora make it meaningless | Hybrid | Confirmed | Medium | Open |
| TD-053 | Ties are common and the chunk-ID tie-break is arbitrary | Hybrid | Confirmed | Medium | Open |
| TD-054 | Hybrid retrieval depends on the dense model, with no fallback | Hybrid | Confirmed | Low | Open |
| TD-055 | Metadata and temporal filters are not implemented | Retrieval | Confirmed | Medium | Deferred |
| TD-056 | Real-model runs print library progress output | Environment | Observed | Low | Open |
| TD-057 | Evaluation cutoffs above the hybrid candidate depth are not comparable | Hybrid, evaluation | Confirmed | Medium | Open |
| TD-058 | Long ordinal suffixes: unverified list, unsupported forms, partial boundary tests | Chunking | Confirmed | Medium | Open |
| TD-059 | `doc_id` identifies the source file, not the ingestion variant | Ingestion, provenance | Confirmed | Medium | Open |
| TD-060 | Division headings printed with `((` are not recognised by the chunker | Chunking | Confirmed | Medium | Open |
| TD-061 | Running headers stay in chunk text and can affect BM25 ranking | Ingestion, BM25 | Confirmed | Medium | Open |
| TD-062 | Corpus builds and anchors are tied to the whole-repository code version | Provenance | Confirmed | Low | Open |
| TD-063 | Segmentation rules rest on the sources' formatting | Provision anchors | Confirmed | Medium | Open |
| TD-066 | A web demo test fails intermittently | Testing | Observed | Low | Open |
| TD-067 | Summary sentences are checked for citations, not content | Answer quality | Observed | Medium | Open |
| TD-068 | Claims of absence cannot be quoted | Answer quality | Observed | Medium | Open |
| TD-069 | Yes/no and false-premise questions can be answered without an explicit yes or no | Answer quality | Observed | Medium | Resolved |
| TD-070 | Quotations that cut off a condition make the support check reject correct claims | Answer quality | Observed | Medium | Open |
| TD-071 | A refused widening drops the rewrite, with no fallback to a narrower one | Answer quality | Observed | Low | Open |
| TD-072 | A direct answer is withheld if any one of its basis claims fails | Answer quality | Observed | Medium | Open |
| TD-073 | Code Art. 140-bis is cited without its rule that the remedies are alternative | Answer quality | Observed | Medium | Open |
| TD-074 | Generation states a rule twice, as a source statement and as an inference | Answer quality | Observed | Low | Open |

## Ingestion and chunking (Phase 2)

### TD-001 · No OCR for scanned PDFs
- **Kind:** Confirmed · **Priority:** Medium (affects only scanned sources, and fails loudly) · **Status:** Deferred (the spec asks the MVP to detect the case, not solve it)
- **Evidence:** `src/ingestion.py` rejects image-only PDFs with an explicit OCR message. Image-only pages inside a readable PDF produce a warning and are left out. Both are tested.
- **Impact:** Scanned legislation or case law cannot be ingested. Partially scanned documents are ingested with missing pages.
- **Follow-up:** Decide whether OCR belongs in the project or in a documented manual step before ingestion.

### TD-002 · Ingestion never run on real legal documents
- **Kind:** Confirmed · **Priority:** High (every later result rests on chunk quality) · **Status:** Open
- **Evidence:** `data/raw/` holds only `.gitkeep`. Every ingestion and chunking test builds synthetic TXT, or synthetic PDFs with PyMuPDF's `insert_text`.
- **Impact:** Behaviour on real layouts is unknown: multi-column pages, running headers and footers, footnotes, hyphenation, tables. The README lists these as limitations, but none has been observed or measured.
- **Follow-up:** Ingest a small set of public legal texts the project is permitted to process. Review the chunks by hand and record concrete failure cases here.
- **Depends on:** Choosing a permitted corpus.

### TD-003 · Structure detection is heuristic and narrow
- **Kind:** Confirmed · **Priority:** Medium (wrong boundaries degrade chunks and structural search) · **Status:** Open
- **Evidence:** `src/chunking.py` recognises article and section headings in English and Italian only, and only when the number is followed by nothing, a separator, or a parenthesised title. `Art. 1 Oggetto` and `§ 1` are not recognised. Numbered lists inside articles are treated as paragraphs.
- **Impact:** Unrecognised headings lose their article metadata, which also removes the `art:` token used by BM25 (TD-011).
- **Follow-up:** Extend the patterns only for formats actually found in TD-002. Add each as a test case.
- **Depends on:** TD-002.

### TD-004 · Chunks carry no document title; metadata only via sidecars
- **Kind:** Confirmed · **Priority:** Medium (needed before citations are displayed) · **Status:** Open
- **Evidence:** `LegalChunk` has `chunk_id`, `doc_id`, `text`, `chunk_index`, `location`, `metadata`. `LegalDocument.title` is not written by `src/chunk_store.py`. Legal metadata comes only from optional `<file>.meta.json` sidecars.
- **Impact:** A citation can show a file path but not a title. Jurisdiction, dates and authority are empty unless someone writes sidecars by hand.
- **Follow-up:** Add the title to the chunk record before the citation phase. This is a schema change that needs re-ingestion; chunk IDs would not change.

### TD-005 · IDs and file hashes depend on line endings
- **Kind:** Confirmed (mechanism demonstrated; no current data is affected) · **Priority:** Medium (nothing is broken today; it must be decided before text sources are shared through Git) · **Status:** Open
- **How the values are computed:** `doc_id` is `doc-` plus the first 16 hex characters of the SHA-256 of the file's bytes (`src/ingestion.py`). A chunk ID is `<doc_id>-<index>-<hash of the chunk text>` (`src/chunking.py`). The evaluation report records the SHA-256 of the bytes of the chunk, query and judgment files (`_file_info` in `src/retrieval_eval.py`).
- **Demonstrated:**
  - The same TXT document saved with LF and with CRLF endings gets different `doc_id`s and therefore different chunk IDs. The extracted text, the chunk texts and the text-hash part of each chunk ID are identical.
  - On the development machine (Git for Windows, where `core.autocrlf=true` comes from Git's system configuration), the tracked fixture files are LF in the commit and CRLF in the working copy. The file hash the evaluation report records for them differs accordingly. The repository has no `.gitattributes`.
  - Chunk IDs stored inside a chunk file are literal strings: reading the fixture chunk file gives the same IDs with either line ending.
- **Not demonstrated (potential impact):** No source document is version-controlled (`data/raw/` and `data/processed/` are git-ignored), and no curated judgments exist, so nothing is affected today. If TXT sources were shared through Git and re-ingested on a platform with different line-ending conversion, their chunk IDs would differ and judgments would be rejected as referring to unknown chunks. A benchmark shared as a chunk file would keep its IDs; only the report's file hashes would differ. PDFs are binary and should not be converted by Git; this was not tested.
- **Follow-up:** Add a `.gitattributes` that fixes line endings for data and fixtures, or compute `doc_id` from normalised text. Decide when choosing how the TD-015 corpus is distributed.

### TD-006 · Ingestion CLI crashes on some file names when output is piped
- **Kind:** Confirmed (reproduced by hand with the current code; no automated test covers it) · **Priority:** Low (narrow conditions; the chunk file is still written) · **Status:** Open
- **Evidence in code:** `_print_report` in `src/ingestion.py` prints each ingested file's path to stdout. `main` does not call `sys.stdout.reconfigure(errors="replace")`, which the other three CLIs do.
- **Reproduction:** Running the repository's current `python -m src.ingestion` on Windows with stdout piped (encoding cp1252), on temporary input files created outside the repository:
  - A successfully ingested file named in Greek letters: `UnicodeEncodeError`, exit code 1, no summary printed. The chunk file was written.
  - A file with an accented name that cp1252 can represent (`società.txt`): no error.
  - A Greek-named file that fails ingestion: no error, because failures are printed to stderr, which escapes such characters.
  - The first case with `PYTHONIOENCODING=utf-8` or `PYTHONUTF8=1`: no error.
- **Not tested:** An interactive Windows console, and other operating systems.
- **Impact:** In the failing case the per-file report is lost and the exit code signals failure although ingestion completed.
- **Follow-up:** Apply the same one-line stdout setting to the ingestion CLI, with a test.

### TD-007 · Effect of chunking choices on retrieval is unmeasured
- **Kind:** Hypothesis · **Priority:** Low (no evidence of a problem) · **Status:** Open
- **Evidence:** By design, overlap is applied only when an oversized paragraph is split, chunks never cross article or section headings, and sizes are in characters.
- **Impact:** Unknown. These choices may help or hurt retrieval.
- **Follow-up:** Compare chunk settings on the benchmark. Change nothing without that comparison.
- **Depends on:** TD-015, TD-016.

### TD-008 · DOCX and non-UTF-8 text are not supported
- **Kind:** Confirmed · **Priority:** Low (the spec makes DOCX optional) · **Status:** Deferred
- **Evidence:** `SUPPORTED_SUFFIXES = (".pdf", ".txt")`. Text that is not valid UTF-8 is rejected with a conversion message.
- **Follow-up:** Add only if real sources require it.

### TD-009 · PyMuPDF is AGPL-licensed
- **Kind:** Confirmed · **Priority:** Low (fine for a public academic prototype) · **Status:** Open
- **Evidence:** `requirements.txt` pins `PyMuPDF==1.28.2` and notes the AGPL-3.0 or commercial licence.
- **Impact:** Constrains distributing the project as part of a closed product.
- **Follow-up:** Revisit if the project's licensing goals change.

### TD-058 · Long ordinal suffixes: unverified list, unsupported forms, partial boundary tests
- **Kind:** Confirmed (current behaviour, read from the code and tested where noted); the suffix list itself is unverified · **Priority:** Medium (a wrong or missing identifier changes article labels, BM25 structural tokens and chunk boundaries) · **Status:** Open
- **Current implementation (commit `722c075`):** `src/chunking.py` accepts the nine original suffixes (`bis` to `decies`) after a hyphen, a space or nothing, as before. It adds fourteen suffixes, accepted only after a hyphen: `undecies`, `duodecies`, `terdecies`, `quaterdecies`, `quinquiesdecies`, `sexiesdecies`, `septiesdecies`, `octiesdecies`, `noviesdecies`, `vicies`, and the alternative forms `quindecies`, `sedecies`, `duodevicies`, `undevicies`. Article headings and paragraph numbers use the same list, so a recognised suffix also decides where blocks split.
- **Update after the 2026-11-05 trial audit (the change following `dc93ef8`):**
  - Two hyphenated spellings found in the Privacy Code were added to the hyphen-only group: `sex-decies` and `septies-decies`. Before, `Art. 2-sex-decies` was labelled `2` and `Art. 2-septies-decies` was labelled `2-septies`, each colliding with another article. Paragraph numbers use the same list, so `1-sex-decies.` and `1-septies-decies.` now get a label and start a block (tested).
  - Article headings accept a numeric sub-number directly after a suffix: `Art. 2-quaterdecies.1`, previously labelled `2-quaterdecies`, keeps its full label (tested). A sub-number is not accepted after a bare number (`Art. 12.1` is still read as article `12`, `Art. 5. Scope` as `5`) or in paragraph numbers.
  - On the trial's real PDFs (`data/raw/trial-2026-10-10/`, git-ignored), the block structure before and after this change is identical except for these three labels on page 9 of the Privacy Code.
- **Observed in real text (2026-11-05):** in the main body of the trial's Privacy Code, a user-provided transcription whose text has not been verified against an official source, every suffix in an article heading follows an ASCII hyphen-minus (36 headings) and no other dash occurs before a suffix anywhere in the text. The suffixes found beyond `decies` are `undecies`, `duodecies`, `terdecies`, `quaterdecies`, `quaterdecies.1`, `quindecies`, `quinquiesdecies`, `sex-decies` and `septies-decies`. Normattiva's (non-official) HTML of the same act, saved on 2026-10-10, uses the same labels.
- **Limitations of the current implementation:**
  - The fourteen forms added in `722c075` come from general knowledge of Italian drafting practice. Six of them (`undecies`, `duodecies`, `terdecies`, `quaterdecies`, `quindecies`, `quinquiesdecies`), and the two hyphenated spellings, occur in the trial transcription described above; none has been checked against an authentic legal text (TD-002).
  - Variant spellings are not linked: `2-sexiesdecies` and `2-sex-decies` would be two different article labels, as would `2-quindecies` and `2-quinquiesdecies`. The trial transcription has both `Art. 2-quindecies` and `Art. 2-quinquiesdecies` on page 9; whether they are one article or two is unresolved.
  - The meaning of a sub-number (`.1`) is not recorded; it is kept as part of the label only.
  - Unsupported forms:
    - An added suffix after a space or with no separator (`Art. 2 undecies`, `Art. 2undecies`, `1 undecies.`) is not recognised as part of a heading or a paragraph number (tested).
    - Any separator other than the ASCII hyphen-minus before an added suffix, such as an en dash, a non-breaking hyphen (U+2011) or a line break inside `2-undecies`, is not matched (follows from the pattern; not tested).
    - Suffixes outside the list (`2-tricies`) and two-word forms (`2-vicies semel`) are read as article `2` (tested as a known limitation).
  - Boundary tests cover one layout: an inserted paragraph written `1-<suffix>.` after a long paragraph, and a `2-<suffix>` article heading between two other articles. Not covered by any label or boundary test: parenthesised paragraph labels with an added suffix (`(1-undecies)`, `1-undecies)`), and an added-suffix paragraph reached through an overlapping cut inside an oversized block.
- **Impact:**
  - An article heading with an unlisted suffix, or with a dash other than the hyphen-minus, is labelled with its bare number, as every long suffix was before `722c075`. It is then indexed as `art:<number>` and competes with that article in BM25 (TD-011).
  - An article heading with an added suffix after a space or with no separator is not recognised at all, as before `722c075`. Its text stays in the previous unit and carries that unit's article label.
  - A paragraph number with an unsupported form gets no label and does not start a new block, so a chunk may be cut inside it.
- **Proposed follow-up (not done unless stated):**
  - At the TD-002 trial ingestion, compare the detected article labels with each act's official list of articles. Record which suffix spellings and dash characters actually occur. *Partly done for the Privacy Code main body, on a transcription (see above); not done against an official list or for the GDPR, which has no suffixed articles.*
  - Extend the suffix list or the accepted separators only for forms found there, each with a test. *Done for `sex-decies`, `septies-decies` and the `.1` sub-number.*
  - Add label and boundary tests for parenthesised added-suffix paragraph numbers, and for an added-suffix paragraph reached through an overlapping in-block cut.
  - Make any change before relevance judgments exist: it changes chunk IDs (TD-016).
- **Depends on:** TD-002.

### TD-059 · `doc_id` identifies the source file, not the ingestion variant
- **Kind:** Confirmed · **Priority:** Medium (needed before the provision store and retrieval corpus are built) · **Status:** Open
- **Evidence:** `load_document` in `src/ingestion.py` sets `doc_id` to `doc-` plus the first 16 hex characters of the SHA-256 of the source file's bytes. The optional end boundary (`--end-before`, added during P0) does not change it, so a whole-file run and a boundary-limited run of the same file produce chunks with the same `doc_id`, and their chunk IDs coincide for every chunk the cut does not affect (411 of 412 in the trial's Privacy Code run). Chunk records do not record the boundary or any other processing option. In the real-corpus trial the two outputs are told apart only by the git-ignored trial manifest (output path, output hash, recorded boundary).
- **Impact:** If chunks from two ingestion variants of one source were mixed, or if a judgment, citation or evidence record referred only to `doc_id` or `chunk_id`, it could not be stated which corpus build the passage came from.
- **Follow-up (P1 requirement):** the provision store and the retrieval corpus must identify the corpus build / ingestion variant (source hash plus processing options such as the end boundary and chunk settings) for every passage, and must not rely on `doc_id` alone. Whether `doc_id` itself should change is a separate decision.
- **Progress (P1.1):** `src/corpus_identity.py` defines `IngestionVariant` (`variant_id` from the source and sidecar hashes, the reader selected by the file extension, `end_before`, chunk settings, the Git commit with its clean or dirty state, and the PyMuPDF and Python versions) and `CorpusBuild` (`build_id` from the sorted variant IDs and the assembly format, at most one variant per source file). Output path, hash, size and chunk count are recorded beside them, not hashed. Still open: ingestion, corpus assembly, chunk records, retrieval and evaluation do not use these IDs yet, so no existing output carries a `variant_id` or `build_id`.
- **Progress (P1.3):** corpus builds (`src/corpus_build.py`) create one `IngestionVariant` per source and a `CorpusBuild`, and record them with every output hash in `data/processed/builds/<build_id>/build.json`. Segment maps and passage links carry the build and variant IDs, and the explorer shows them with every result. Chunk records themselves still carry only `doc_id`; a passage is identified by its build directory and links. Still open until a recorded build exists (it needs a clean tree after the P1.3 commit).

## Provision store and corpus explorer (P1.3)

### TD-060 · Division headings printed with `((` are not recognised by the chunker
- **Kind:** Confirmed · **Priority:** Medium · **Status:** Open
- **Evidence:** `data/reference/parser_crosscheck.md`. The section rule in `src/chunking.py` accepts only lines that start with the division word, so `(( CAPO II`, `(( CAPO III`, `(( CAPO IV` and `(( CAPO 0.I` in the Privacy Code are read as text. 21 articles get a wrong `section` (`CAPO I` or `TITOLO I`), and the headings with their titles end up in the chunk text of the article before them (chunks 8, 33 and 42, under Articles 2-bis, 2-decies and 2-terdecies) or of a division chunk (chunk 300).
- **Impact:** the chunk `section` field is wrong for those passages, and chunk text attributed to an article contains a division heading.
- **Mitigation (P1.3):** the provision store takes the hierarchy from the inventory, never from the chunk. Passage links report the heading text as `division_heading` context of the chunk, and article evidence comes only from article segments. The chunker is unchanged.
- **Follow-up:** accept a leading `((` in the section rule. That changes chunks and their IDs, so it needs a new build and is a separate decision.

### TD-061 · Running headers stay in chunk text and can affect BM25 ranking
- **Kind:** Confirmed · **Priority:** Medium · **Status:** Open
- **Evidence:** the segment maps classify 352 running-header lines of the GDPR (`4.5.2016`, `L 119/N`, `Gazzetta ufficiale dell'Unione europea`, `IT`) and 106 of the Privacy Code (`D.Lgs. 30 giugno 2003, n. 196 — testo trascritto`, `Pagina N`) as `page_furniture`. The chunker keeps them in chunk text, and BM25 indexes chunk text, so their words count towards the score of the chunks they fall in.
- **Impact:** the effect on ranking is not measured (no benchmark, TD-015). Evidence text and passage links exclude the headers; the ranking does not. Scores are uncalibrated in any case.
- **Follow-up:** index text without page furniture, or strip headers before chunking (which changes chunks and IDs). Decide with the P2 benchmark.

### TD-062 · Corpus builds and anchors are tied to the whole-repository code version
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** a variant records the P1.1 code version of the whole repository (commit plus dirty fingerprint). Any commit or uncommitted change, including documentation, gives new variant and build IDs, and segment maps can be written only with the code the build was made with.
- **Impact:** a new build is needed after every change, and build IDs differ across commits that did not touch ingestion. Builds are cheap, but directories accumulate.
- **Follow-up:** scope the code identity to the files that affect extraction and chunking (a P1.1 decision).

### TD-063 · Segmentation rules rest on the sources' formatting
- **Kind:** Confirmed (the rules) · Hypothesis (that they hold beyond the checked cases) · **Priority:** Medium · **Status:** Open
- **Evidence:** the rules in `data/reference/instruments.json` are exact markers and patterns, each with an expected count:
  - an editorial note (`AGGIORNAMENTO (n)`) runs from its separator line to the next heading; this holds in all 20 cases, but only a person can confirm that no article text follows a note;
  - GDPR footnotes are recognised only inside articles and end at the first `pag. N).` within 600 characters (3 cases); footnote lines in the recitals stay recitals text;
  - region markers are line prefixes that must occur exactly once.
- **Impact:** a different source formatting fails the build instead of being misclassified, unless it keeps every count unchanged.
- **Follow-up:** check segment boundaries by hand for the provisions of the first demonstration.

### TD-064 · Official-source checks are recorded but neither shown nor re-verifiable
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:**
  - The review ledger's optional `official_check` (`src/provisions.py`, `parse_official_check`) stores the official text's SHA-256, not the text itself.
  - The explorer output (`legal-rag.provision-explorer/2`) shows the review's status, reviewer, date, outcome and corrections, but not the check. Only its effect appears, through the reason `official_text_differs`.
  - The shipped GDPR text is the 2016 original publication. Its Art. 56 differs from the EUR-Lex consolidated text by corrigenda C2 and C3 (two words). A check against that text would record `differs`.
- **Impact:**
  - Without a saved copy of the official text, a later reader cannot recompute a recorded `match_status` from the repository alone.
  - A reviewer reads the check in the ledger, not in the explorer.
- **Follow-up:** if needed, keep the compared official texts beside the ledger and show the check in a later explorer schema version.

### TD-065 · Comparison normalisation is minimal by design
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** profile `ws-markers-softhyphen-v1` (`src/text_normalization.py`) applies no Unicode normalisation: precomposed `è` and `e` with a combining grave accent compare as different. It accepts only the EUR-Lex marker labels `B`, `M<n>`, `A<n>` and `C<n>`, and only when the label stands apart from the next word.
- **Impact:** a text that differs only in these respects is reported as `differs`, a false difference. No difference is ever hidden.
- **Follow-up:** if a real case needs it, add a new profile (for example with NFC). Never change `ws-markers-softhyphen-v1` in place, because recorded checks name it.

## BM25 retrieval (Phase 3)

### TD-010 · No stemming, abbreviation or synonym matching
- **Kind:** Confirmed · **Priority:** Medium (a known recall gap in Italian) · **Status:** Open
- **Evidence:** `tests/test_retrieval.py` records non-matches: `obblighi`/`obbligo`, `lavoratori`/`lavoratore`, `sanzioni`/`sanzione`, `decreto legislativo`/`d.lgs.`, `licenziamento`/`recesso`.
- **Impact:** Queries miss passages that use a different word form or an abbreviation.
- **Follow-up:** Evaluate an Italian stemmer on the benchmark. It may merge distinct legal terms, so adopt it only if the measured result is better.
- **Depends on:** TD-015.

### TD-011 · Structural tokens have known gaps
- **Kind:** Confirmed, with one Observed effect · **Priority:** Low · **Status:** Open
- **Evidence:** `art:` and `par:` tokens come only from chunk metadata, so they exist only where the chunker detected a heading (TD-003). Only the first number after a keyword is linked (`artt. 5 e 6`). Observed on a demo corpus where four of six chunks belonged to one article: a chunk citing that article ranked third, above two of its chunks.
- **Impact:** Article lookup is weaker for undetected headings, ranges, and articles that dominate a small corpus.
- **Follow-up:** Revisit with real documents (TD-002).

### TD-012 · Positive IDF overrides a private method of `rank-bm25`
- **Kind:** Confirmed · **Priority:** Low (the dependency is pinned and the formula is tested) · **Status:** Open
- **Evidence:** `_PositiveIdfBM25._calc_idf` in `src/retrieval.py` replaces a private method of `rank_bm25.BM25Okapi` and sets its `average_idf` attribute.
- **Impact:** A library upgrade could change the internals. The hand-computed formula tests would catch a change in results.
- **Follow-up:** Keep the pin, or implement the short BM25 formula in the project and drop the reliance on internals.

### TD-013 · Indexes are rebuilt per run; cost at scale is unmeasured
- **Kind:** Hypothesis · **Priority:** Low (no measured problem) · **Status:** Open
- **Evidence:** `BM25Retriever` tokenises the whole corpus on construction and scores every chunk per query. `DenseRetriever` compares the query with every chunk in memory. `HybridRetriever` (Phase 5) holds both indexes and runs both scans, one after the other, for every query. No timing has been taken on a realistic corpus.
- **Follow-up:** Measure index and query time on the TD-002 corpus before deciding whether persistence or a vector index is needed.
- **Depends on:** TD-002.

### TD-014 · Document title is not searchable
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** A consequence of TD-004. `index_tokens` indexes text, section heading, article and paragraph only.
- **Follow-up:** Index the title once TD-004 adds it.
- **Depends on:** TD-004.

## Retrieval evaluation (Phase 4A)

### TD-015 · No curated legal benchmark
- **Kind:** Confirmed · **Priority:** High (no quality claim or tuning decision is possible without it) · **Status:** Open
- **Evidence:** `data/evaluation/` holds only `.gitkeep`. The only evaluation data is `tests/fixtures/synthetic_retrieval/`: nine invented passages, six queries, eight judgments. On it, `bm25` and `bm25-okapi` produce identical scores.
- **Impact:** The project's research questions (hybrid vs dense, effect of reranking) cannot be answered. Several items here are blocked on it.
- **Follow-up:** Build queries and graded judgments over a real corpus, judged by people qualified to assess legal relevance. Record the labelling guidelines and the chunk settings used.
- **Depends on:** TD-002, TD-005.

### TD-016 · Judgments are tied to chunk IDs, with no migration
- **Kind:** Confirmed · **Priority:** Medium (makes chunking experiments expensive) · **Status:** Open
- **Evidence:** Chunk IDs change with document bytes and with `CHUNK_SIZE`/`CHUNK_OVERLAP`. `check_judged_chunks_exist` detects stale judgments and stops; nothing remaps them.
- **Impact:** Any change to chunking invalidates the benchmark and requires relabelling.
- **Follow-up:** Freeze chunk settings for the benchmark, or judge at a level that survives re-chunking (document plus article, or character span).

### TD-017 · Recall comparison is skewed by result counts
- **Kind:** Observed · **Priority:** Medium (affects every comparison between BM25 and dense or hybrid) · **Status:** Open
- **Evidence:** BM25 returns only chunks that share a query word. Dense retrieval always returns `top_k`, and hybrid retrieval returns results whenever dense does. With a deterministic fake encoder on the nine-chunk fixture, dense recall@10 was 1.000 simply because k exceeded the corpus size. In the Phase 5 smoke run with the real model on the same fixture, mean recall@5 was 0.625 for BM25 and 1.000 for both dense and hybrid; five results out of nine chunks cover most of the corpus.
- **Impact:** Recall at a k near the corpus size favours dense and hybrid retrieval for a reason unrelated to quality.
- **Follow-up:** Compare at k well below the corpus size, and report how many results each retriever returned.
- **Depends on:** TD-015.

### TD-018 · No significance testing; unjudged chunks count as misses
- **Kind:** Confirmed · **Priority:** Medium (small query sets give unstable means) · **Status:** Open
- **Evidence:** `src/retrieval_eval.py` reports unweighted means only. Retrieved chunks without a judgment are treated as not relevant. Relevance is chunk-level only.
- **Follow-up:** Add confidence intervals once a benchmark exists. Judge the pooled top results of every retriever being compared.
- **Depends on:** TD-015.

### TD-019 · Reports do not record library versions or model revision
- **Kind:** Confirmed · **Priority:** Medium (needed to reproduce a dense result) · **Status:** Open
- **Evidence:** The JSON report holds the retriever name, the model name and prefixes, the k values, and input file hashes. For hybrid runs it also holds the fusion method, `rrf_k` and both candidate depths. It holds no package versions and no model revision.
- **Follow-up:** Add the versions of the retrieval libraries and the resolved model revision to `retriever_details`.
- **Depends on:** TD-028.

## Dense retrieval (Phase 4B)

### TD-020 · Short cross-language queries can miss
- **Kind:** Observed (one three-passage synthetic check) · **Priority:** Medium · **Status:** Open
- **Evidence:** With `intfloat/multilingual-e5-small`, the Italian query `notifica di una violazione dei dati` ranked the English data-breach passage last (0.776), behind two unrelated Italian passages (0.822, 0.808). The English query, and a longer Italian query, ranked it first.
- **Impact:** Italian questions may not surface relevant English sources, and the reverse.
- **Follow-up:** Include cross-language queries in the benchmark. Compare other models only against that evidence.
- **Depends on:** TD-015.

### TD-021 · Similarity scores are closely bunched
- **Kind:** Observed · **Priority:** Medium (matters for thresholds and for telling close passages apart) · **Status:** Open
- **Evidence:** On the synthetic fixture, the query `obblighi del datore di lavoro` scored "Obblighi dei lavoratori" 0.9057 and "Obblighi del datore di lavoro" 0.9026. Across the runs made so far, scores ranged from about 0.75 to 0.91, including for unrelated passages.
- **Impact:** Small score differences decide the ranking, and a fixed score threshold would separate relevant from irrelevant poorly.
- **Follow-up:** Measure score distributions for relevant and non-relevant chunks on the benchmark.
- **Depends on:** TD-015.

### TD-022 · Silent truncation at 512 tokens
- **Kind:** Confirmed (limit); measured on synthetic text · **Priority:** Medium (default settings fit, with little margin for citation-dense text) · **Status:** Open
- **Evidence:** The model truncates inputs at 512 tokens. `CHUNK_SIZE` is in characters. Measured with the model's tokenizer: a 1200-character chunk is about 260–280 tokens of prose and about 480 tokens when dense with citations. Prose exceeds the limit between 2,000 and 2,400 characters.
- **Impact:** The tail of a long chunk is left out of its embedding with no warning. Raising `CHUNK_SIZE` makes this common.
- **Follow-up:** Count tokens when embedding, and report how many chunks were truncated.

### TD-023 · The embedding model is not legally validated
- **Kind:** Confirmed (fact); impact unmeasured · **Priority:** Medium · **Status:** Open
- **Evidence:** `intfloat/multilingual-e5-small` is a general multilingual model with no legal-domain tuning. It has been run only on synthetic passages.
- **Follow-up:** Treat it as a baseline. Compare alternatives on the benchmark.
- **Depends on:** TD-015.

### TD-024 · Dense retrieval ignores structural metadata
- **Kind:** Opportunity · **Priority:** Low (no evidence of benefit yet) · **Status:** Open
- **Evidence:** `DenseRetriever` embeds `passage_prefix + chunk.text` only. A chunk that continues an article carries no heading in its embedded text, unlike in the BM25 index.
- **Follow-up:** Test whether adding the section and article heading to the embedded text helps. It would change the cache key and consume tokens (TD-022).
- **Depends on:** TD-015.

### TD-025 · Input prefixes are chosen by a name heuristic
- **Kind:** Confirmed · **Priority:** Low (correct for the configured model) · **Status:** Open
- **Evidence:** `input_prefixes` adds `query: `/`passage: ` when the model name contains an `e5` part, and nothing otherwise.
- **Impact:** A model that needs different instructions, or an E5 model loaded from a renamed local path, would silently get the wrong prefixes.
- **Follow-up:** Make the prefixes explicit settings, or read them from the model's own configuration.

### TD-026 · No relevance cut-off
- **Kind:** Confirmed · **Priority:** Medium (needed for abstention) · **Status:** Open
- **Evidence:** `DenseRetriever.search` returns `top_k` chunks whenever the corpus has that many. `HybridRetriever` inherits this: a query with no lexical match still returns the dense candidates (tested). `MIN_RETRIEVAL_SCORE` is defined in `src/config.py` and read nowhere.
- **Impact:** Unrelated passages are returned for questions the corpus cannot answer.
- **Follow-up:** See TD-043.

## Embedding cache and model identity

### TD-027 · Cache key does not cover model revision or library version
- **Kind:** Confirmed · **Priority:** Medium (can serve stale embeddings silently) · **Status:** Open
- **Evidence:** `_cache_key` hashes a format tag, the model name, the passage prefix, and each chunk's ID and text. It does not include the model's revision, the truncation length, or library versions.
- **Impact:** After a model is updated under the same name, cached embeddings from the old weights are reused. The README tells users to clear the cache by hand.
- **Follow-up:** Add the resolved model revision to the key.
- **Depends on:** TD-028.

### TD-028 · Model revision is not pinned
- **Kind:** Confirmed · **Priority:** Medium (reproducibility) · **Status:** Open
- **Evidence:**
  - `SentenceTransformerEncoder` loads the embedding model by name with no `revision`. The revision cached during verification was `614241f`.
  - `CrossEncoderScorer` (`src/reranking.py`) also loads the reranker by name with no `revision`. The revision of `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` downloaded on 2026-11-06 and used by the first real smoke run is `1427fd652930e4ba29e8149678df786c240d8825` (recorded only; nothing is pinned).
- **Impact:** Two installations can use different weights under the same model name.
- **Follow-up:** Add an optional revision setting and record the resolved revision (TD-019).

### TD-029 · Cache files are never cleaned up
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** Each new combination of chunks and model writes a new `.npy` file under `data/indexes/embeddings/`. Nothing removes old ones.
- **Follow-up:** Document or add a simple prune step if the directory grows.

## Hybrid retrieval (Phase 5)

### TD-049 · RRF parameters are untuned defaults
- **Kind:** Confirmed (fact); effect unmeasured · **Priority:** Medium (they shape every hybrid ranking) · **Status:** Open
- **Evidence:** `RRF_K=60`, `BM25_TOP_K=20` and `DENSE_TOP_K=20` are conventional starting values taken from the existing configuration defaults. Both retrievers have equal weight. None was chosen from data, because no benchmark exists.
- **Impact:** Unknown. Different values can change the fused order (a test shows `rrf_k=1` and `rrf_k=60` ordering the same lists differently).
- **Follow-up:** Tune on the benchmark, and only then consider per-retriever weights.
- **Depends on:** TD-015.

### TD-050 · RRF ignores score magnitude
- **Kind:** Confirmed (by design) · **Priority:** Low (no evidence that it hurts) · **Status:** Open
- **Evidence:** `reciprocal_rank_fusion` uses each chunk's position only. A first place won by a wide margin counts the same as one won narrowly. Scores were deliberately not normalized: BM25 scores are unbounded and corpus-dependent, and dense scores are bunched (TD-021).
- **Follow-up:** Compare with a score-aware fusion only when benchmark data can show a difference.
- **Depends on:** TD-015.

### TD-051 · The fused score is not a calibrated confidence
- **Kind:** Confirmed · **Priority:** Medium (it will be tempting to threshold it for abstention) · **Status:** Open
- **Evidence:** A fused score is a sum of `1 / (rrf_k + rank)` terms. With the defaults it lies between 1/80 and 2/61 whatever the query, including queries the corpus cannot answer. It says nothing about relevance in absolute terms.
- **Impact:** It cannot serve as a relevance threshold, and it is not comparable across queries or settings.
- **Follow-up:** See TD-043.

### TD-052 · "Found by both" always wins, and small corpora make it meaningless
- **Kind:** Confirmed (property of the formula); Observed on the fixture · **Priority:** Medium (it affects any evaluation on a small corpus) · **Status:** Open
- **Evidence:** A chunk returned by both retrievers outranks any chunk returned by only one whenever the candidate depth is below `rrf_k + 2`, which holds at the defaults (20 against 62). A test covers it. Dense retrieval returns candidates for every query (TD-026), so on a corpus with no more chunks than `DENSE_TOP_K` its list is the whole corpus. On the nine-chunk fixture the CLI reports "BM25 5, dense 9" candidates: every BM25 match is automatically "found by both".
- **Impact:** On small corpora the hybrid order is the BM25 matches first, then the remaining chunks in dense order. Hybrid scores on the synthetic fixture therefore say nothing about fusion quality.
- **Follow-up:** Evaluate on a corpus much larger than the candidate depths.
- **Depends on:** TD-002, TD-015.

### TD-053 · Ties are common and the chunk-ID tie-break is arbitrary
- **Kind:** Confirmed (design); Observed on the fixture · **Priority:** Medium (it decided a top result) · **Status:** Open
- **Evidence:** Equal fused scores are ordered by `chunk_id`, which is deterministic but unrelated to relevance, and arbitrary across documents because document IDs are hashes. Ties arise easily: a chunk ranked 1st and 2nd ties exactly with one ranked 2nd and 1st. With the real model on the fixture, the query `obblighi del datore di lavoro` produced exactly that tie for its top two results (both 0.0325), so the first result, and that query's reciprocal rank, were decided by the chunk ID.
- **Impact:** Measured hybrid metrics can depend on the tie-break.
- **Follow-up:** Count how often ties occur on the benchmark before choosing another rule.
- **Depends on:** TD-015.

### TD-054 · Hybrid retrieval depends on the dense model, with no fallback
- **Kind:** Confirmed (by design) · **Priority:** Low · **Status:** Open
- **Evidence:** `HybridRetriever.search` does not catch errors from either retriever, and the CLI exits with code 2 when the embedding model cannot be loaded (both tested). It never returns BM25-only results in place of hybrid ones.
- **Impact:** Hybrid search is unavailable wherever the model is (TD-038), and every search pays for both scans (TD-013).
- **Follow-up:** None. An explicit, visible fallback could be added if a use case needs it.

### TD-055 · Metadata and temporal filters are not implemented
- **Kind:** Confirmed · **Priority:** Medium · **Status:** Deferred (decided when Phase 5 was designed)
- **Evidence:** `MASTER_PROMPT.md` lists "available metadata and temporal filters" under Phase 5. They were left out of the approved Phase 5 scope. No retriever accepts a filter.
- **Reason:** No document has any metadata to filter on (TD-044), and filters would require changing both existing retrievers.
- **Follow-up:** Build them once sources carry metadata.
- **Depends on:** TD-004, TD-044.

### TD-056 · Real-model runs print library progress output
- **Kind:** Observed · **Priority:** Low (cosmetic) · **Status:** Open
- **Evidence:** Running the dense, hybrid or evaluation CLI with the real model prints the embedding library's `Loading weights` progress lines and warnings on stderr, mixed with the program's own messages.
- **Follow-up:** Silence or redirect the library's output in the CLIs.

### TD-057 · Evaluation cutoffs above the hybrid candidate depth are not comparable
- **Kind:** Confirmed (reproduced during the Phase 5 review; tested) · **Priority:** Medium (it can make hybrid look worse in a comparison) · **Status:** Open (flagged by a warning, not prevented)
- **Evidence:** `HybridRetriever` returns at most `bm25_top_k + dense_top_k` results per query (40 by default), while BM25 and dense retrieval return as many as requested. In a review run with the fake encoder on a 120-chunk synthetic corpus where every chunk was judged relevant, at k=100 BM25 and dense each returned 100 results (recall 0.833) and hybrid returned 20 (recall 0.167). Recall@10 was identical for all three. Hybrid returned 20, not 40, because both retrievers had picked the same chunks.
- **Impact:** At a cutoff above the candidate depths, hybrid's lower recall reflects where its ranking ends, not its ranking quality.
- **Mitigation in place:** When a cutoff exceeds a retriever's `max_results`, `src/retrieval_eval.py` adds a warning to the terminal summary and to `warnings` in the report. The metrics are left as computed and the run still succeeds. Tests cover the warning, the unchanged results, and the absence of the warning for BM25, dense, and cutoffs within reach.
- **Remaining gap:** No warning is given for a cutoff between the smaller candidate depth and the maximum, where hybrid may also return fewer results than the cutoff. Each query's `retrieved` list in the report shows the real count.
- **Follow-up:** Decide whether the evaluator should refuse such cutoffs, or whether the candidate depths should grow with the evaluation k. Revisit with TD-049.
- **Depends on:** TD-049.

## Internal coupling and configuration

### TD-031 · Logic is duplicated across retrievers and CLIs
- **Kind:** Confirmed · **Priority:** Low (the parts a reranker would have copied are resolved) · **Status:** Open (partly resolved)
- **Resolved in the refactoring before Phase 6:**
  - Query and `top_k` validation existed three times. It is now `require_query` and `require_positive_int` in `src/retrieval_common.py`, called by `BM25Retriever`, `DenseRetriever` and `HybridRetriever`. Exception types, messages and the order of the checks are unchanged.
  - The `search` protocol was declared twice. `Retriever` is now defined once in `src/retrieval_common.py` and imported by `src/hybrid_retrieval.py` and `src/retrieval_eval.py`.
  - The private-helper import is recorded separately as TD-030.
- **Still duplicated (deliberately deferred):**
  - The duplicate chunk ID check, in `BM25Retriever` and `DenseRetriever`.
  - The chunk-file check with its "chunk file not found" message, in four modules.
  - The default chunk path literal, in five modules.
  - CLI boilerplate: the stdout guard in four CLIs and the settings-loading block in five.
  - Defaults defined twice and kept equal by tests: the embedding model (`src/config.py`, `src/dense_retrieval.py`), and the two candidate depths and the RRF constant (`src/config.py`, `src/hybrid_retrieval.py`).
  - The fake encoder helpers, copied between `tests/test_dense_retrieval.py` and `tests/test_hybrid_retrieval.py`.
- **Not unified on purpose:** `batch_size` in `DenseRetriever` and the evaluator's `k` are checked separately because they raise `ValueError` where the shared helper raises `TypeError`. Merging them would change behaviour.
- **Follow-up:** Share the test fakes when the reranker tests are written. Revisit the rest if another CLI or retriever copies it again.

### TD-032 · Evaluation depends on the ingestion module
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** `src/retrieval_eval.py` imports `display_path` from `src/ingestion.py`, which imports PyMuPDF.
- **Follow-up:** Move the path helper to a module without that dependency.

### TD-033 · Most settings are defined but unused
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** Of the 20 settings, eight are read outside `src/config.py`: `DATA_DIR` (through the raw, processed and evaluation paths), `INDEX_DIR`, `EMBEDDING_MODEL`, `CHUNK_SIZE`, `CHUNK_OVERLAP` and, since Phase 5, `BM25_TOP_K`, `DENSE_TOP_K` and `RRF_K`. The other twelve are read by no code outside `src/config.py`:
  - `RERANKER_ENABLED`, `RERANKER_MODEL`
  - `LLM_PROVIDER`, `LLM_MODEL`, `LLM_API_KEY`
  - `RERANK_TOP_K`, `FINAL_EVIDENCE_COUNT`
  - `CONTEXT_TOKEN_BUDGET`
  - `MIN_RETRIEVAL_SCORE`, `MIN_RERANK_SCORE`
  - `UNDATED_SOURCE_POLICY`, `MAX_GENERATION_RETRIES`

  Nine of them are checked in `_validate`. `LLM_API_KEY`, `MIN_RETRIEVAL_SCORE` and `MIN_RERANK_SCORE` are only parsed; the only other reader of `LLM_API_KEY` is `Settings.require_llm_api_key()`, which only tests call. (The first version of this entry counted `LLM_API_KEY` as validated; it never was.)
- **Impact:** Documented settings with no effect can mislead. Their defaults, including the reranker model name, have never been exercised.
- **Follow-up:** Verify each setting when its phase lands. Remove any that end up unused.

### TD-034 · Layout differs from the spec; no packaging
- **Kind:** Confirmed · **Priority:** Low · **Status:** Open
- **Evidence:** Compared with the layout suggested in `PROJECT_SPEC.md` §5: evaluation lives in `src/retrieval_eval.py`, not in an `evaluation/` directory; dense and hybrid retrieval each have their own module; `indexing.py` and `utils.py` do not exist: index building lives in the retriever modules, and the helpers they share live in `src/retrieval_common.py`. Modules for later phases (`pipeline.py`, `reranking.py`, `generation.py`, `verification.py`, `app/`) are not due yet. The package is named `src`, there is no `pyproject.toml` or `setup.py`, and `python -m src.…` fails when run from another directory.
- **Follow-up:** Update the spec's layout section to match, or restructure once the pipeline module exists.

## Environment, downloads and reproducibility

### TD-035 · Only direct dependencies are pinned
- **Kind:** Confirmed · **Priority:** Medium (installs are not reproducible) · **Status:** Open
- **Evidence:** `requirements.txt` pins five direct dependencies. Transitive ones are not pinned; development used `torch` 2.14.0, `transformers` 5.17.0, `huggingface-hub` 1.33.0 and `numpy` 2.5.3.
- **Follow-up:** Add a constraints or lock file.

### TD-036 · No CI; tested on one platform only
- **Kind:** Confirmed · **Priority:** Medium · **Status:** Open
- **Evidence:** There is no CI configuration. All runs were on Windows 11 with Python 3.13.2. The README states Python 3.11+, which is untested.
- **Follow-up:** Run the default (offline) suite in CI on Windows and Linux for the supported Python versions.

### TD-037 · The real model is exercised only by opt-in tests
- **Kind:** Confirmed · **Priority:** Medium (integration regressions would go unnoticed) · **Status:** Open
- **Evidence:** The default suite uses fake encoders and scorers and replaces the `sentence_transformers` module. Three tests named `test_real_model_smoke` run only with `RUN_REAL_MODEL_TESTS=1` and a model already in the local cache: dense retrieval, hybrid retrieval, and the cross-encoder reranker (`tests/test_reranking.py`, added after `c284fc2`). The reranker test skips when the model is not cached, instead of failing.
- **Follow-up:** Run the opt-in tests in a scheduled or manual CI job with a cached model.
- **Depends on:** TD-036.

### TD-038 · Behind HTTPS inspection, model downloads fail and cached loads are slow
- **Kind:** Observed (development machine) · **Priority:** Low (documented, environment-specific) · **Status:** Open
- **Evidence:**
  - Behind antivirus HTTPS inspection, the Hugging Face client failed with `CERTIFICATE_VERIFY_FAILED`. The README documents a manual, verification-preserving procedure.
  - Found in Phase 5: with the model already cached, a dense search without `HF_HUB_OFFLINE=1` still took 238 seconds, logging 48 certificate errors and 40 retries before using the cache. The same command with `HF_HUB_OFFLINE=1` took 24 seconds. The README now recommends the variable.
  - On Windows without symlink support the model cache also runs in a degraded mode that uses more disk space.
  - On 2026-11-06, on the same Windows development machine, the reranker model (`cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, about 470 MB) downloaded successfully in 123 seconds with the default certificate handling: `SSL_CERT_FILE` was not set and no certificate or TLS error occurred. At that time no antivirus root certificate was present in the Windows certificate stores and no Avast process was running, so HTTPS inspection was apparently not active. Why it was not active (reconfiguration, removal or another cause) was not established, and the slow cached load without `HF_HUB_OFFLINE=1` was not re-measured.
- **Impact:** Every dense, hybrid or dense-evaluation run on such a machine is about four minutes slower unless the variable is set. This applies to any machine where HTTPS inspection is active, including this one if it is re-enabled.
- **Follow-up:** None planned beyond the documentation. An option to load local files only would remove the need for the variable.

### TD-039 · Heavy environment and slow first import
- **Kind:** Observed · **Priority:** Low · **Status:** Open
- **Evidence:** The environment is about 1 GB. The first import of the embedding library took 28 seconds, which is why it is imported lazily. CPU encoding speed on a realistic corpus is unmeasured.
- **Follow-up:** Measure with TD-013.

### TD-066 · A web demo test fails intermittently
- **Kind:** Observed · **Priority:** Low · **Status:** Open
- **Evidence:** two tests that start the local demo server; the cause, presumably timing in that server, was not investigated.
  - `tests/test_web_demo.py::test_requests_from_other_hosts_or_sites_are_refused[headers1]` failed once in a full run on 2026-11-17 (Windows 11, 2234 passed), then passed three times on its own and in a run of its whole file (71 passed).
  - `tests/test_web_demo.py::test_only_json_bodies_are_accepted[multipart/form-data; boundary=x]` failed once in a full run on 2026-11-26 (Windows 11, 2386 passed), then passed three times on its own and in a run of its whole file (73 passed); the next full run passed.
- **Impact:** an occasional red full run that is not a regression.
- **Follow-up:** reproduce it in a loop, find the cause, and make the test deterministic. Not fixed for now (owner's decision, 2026-11-17).

### TD-067 · Summary sentences are checked for citations, not content
- **Kind:** Observed · **Priority:** Medium · **Status:** Open
- **What the check does:** `answer_generation._summary()` shows a summary sentence only if every claim it cites is rated SUPPORTED and in the main answer, and the sentence passes the reference check.
- **What it misses:** whether the sentence says what those claims say.
- **Evidence:** in the offline re-render `2026-11-17-final-summary`:
  - a01's only remaining sentence was "The evidence does not contain any sector-specific rules [C3]", and C3 is the definition of a breach;
  - in a05, a06 and a07 the remaining sentence began with "…adds", "They" or "It", pointing back to a sentence that was left out.
- **Mitigation:** the summary display is off by default (`SHOW_SUMMARY=false`, owner's decision, 2026-11-17).
- **Follow-up:** a per-sentence support check for summaries, judging each sentence against the claims it cites (as the claim support check does), or a summary built from the supported claims themselves. Then turn the display back on.

### TD-068 · Claims of absence cannot be quoted
- **Kind:** Observed · **Priority:** Medium · **Status:** Open
- **Evidence:** a12 asks whether the GDPR sets a 96-hour deadline.
  - The claim that it does not ("il termine … è di 72 ore e non di 96 ore: nelle disposizioni fornite non compare alcun termine di 96 ore") rests on no quotation of the absence.
  - The support check therefore rates it partially supported, and it stays held apart. The repair pass could not confirm it either (`2026-11-24-research-repair`).
- **Impact:** the main answer states the 72-hour rule but does not say that 96 hours is absent from the text. The Art. 33 caveat now names the 96-hour proposal (owner's decision, 2026-11-24).
- **Follow-up:** a deterministic absence check. Accept a claim that a term does not appear only if the term does not occur in the text of the cited provision (normalised comparison), and mark the claim as an absence check rather than a quotation.

### TD-069 · Yes/no and false-premise questions can be answered without an explicit yes or no
- **Kind:** Observed · **Priority:** Medium · **Status:** Resolved (2026-11-26, M1; measured on a single run)
- **Evidence:** live questions on `legal-rag-live.onrender.com`.
  - "Is it true that every company with more than 250 employees must appoint a DPO?"
    - The answer rests on correct claims from GDPR Art. 37(1) and Art. 30(5).
    - It never says "no", and it does not state that the 250-employee threshold belongs to the records duty (Art. 30(5)), not to the appointment of a DPO (Art. 37(1)).
    - The outcome is "answered", because every issue has a supported claim.
  - "Il diritto alla portabilità dei dati si applica anche ai trattamenti basati sul legittimo interesse?", asked twice:
    - the first run kept the "no" only in the model notes, which are not part of the answer;
    - the second run stated it in the answer, as a labelled interpretation.
- **The behaviour is intermittent.** Whether the direct answer reaches the answer varies from run to run on the same question. The benchmark figures come from single runs (`docs/evaluation/answers-v0-results.md`) and do not capture this variance.
- **Impact:** a reader must infer the direct answer from the claims, or find it in the model notes. For a false premise, the correction is implicit.
- **Related:** TD-068. The direct "no" is often a claim of absence ("the text sets no such threshold"), which cannot be quoted.
- **Follow-up:** detect yes/no and false-premise questions in the query analysis and require a direct-answer claim that rests on the cited provisions. Either:
  - the outcome rule treats a missing direct answer as a partial answer; or
  - the page shows the direct answer as a sentence built from supported claims.
- **Change (2026-11-26):**
  - `query-analysis-v4` classifies the form of the question: `yes_no`, `premise` (an open question resting on a fact it states as given) or `open`.
  - For `yes_no` and `premise` questions, `answer-generation-v6` asks for a direct answer: yes, no, partly or cannot_establish, one sentence, and the claims it rests on (`DirectAnswer`, `_direct_answer` in `src/answer_generation.py`).
  - Outcome rule: such a question is `answer` only if the direct answer is shown, otherwise `answer_limited`. Open questions, and results made before the change, keep the rule as it was.
- **Owner's decision (2026-11-26): the direct answer is not support-checked.**
  - It is shown only under mechanical constraints: every claim it rests on is SUPPORTED and in the main answer; its text names no provision outside those claims' items; the page labels it as an interpretation of the statements it rests on, which are marked.
  - Its correctness is measured against `expected_direct_answer` in benchmark answers-v0.
  - **Consequence:** a direct answer that says more than its claims, for example "no" where they support only "partly", is not caught by the system. Only the benchmark comparison and human review catch it.
- **Measured** in `2026-11-26-direct-answer`, a single run on 25 questions (`docs/evaluation/answers-v0-results.md`):
  - question type: 25/25 as expected;
  - direct answer shown and correct on 6 of the 7 yes/no questions;
  - a20's was withheld, because one of its four basis claims was not confirmed (TD-072);
  - a25's says «solo»: a correct inference, not support-checked, by design.
- **Why Resolved:** a yes/no question can no longer end as a complete answer without a direct answer. When none is shown, the outcome is `answer_limited` and the page says why. Still open: run-to-run variance (not measured; the intermittency above) and TD-072.

### TD-070 · Quotations that cut off a condition make the support check reject correct claims
- **Kind:** Observed · **Priority:** Medium · **Status:** Open
- **Evidence:** live answers on `legal-rag-live.onrender.com`. A claim states a rule with its condition, but its quotation stops before the condition. The support check then rates the claim partially supported, and it is held apart although the provision states it:
  - GDPR Art. 33(4): a claim about giving information "in fasi successive" (in phases). Its quotation leaves out "Qualora e nella misura in cui non sia possibile fornire le informazioni contestualmente".
  - GDPR Art. 37(4): a claim about designating a DPO voluntarily. Its quotation leaves out "nei casi diversi da quelli di cui al paragrafo 1".
- **Impact:** correct statements leave the answer, and the answer looks less complete than the evidence allows.
- **Change (2026-11-26):** `claim-repair-v2` lets the repair pass widen a quotation within the same provision, for a claim rated partially supported (`src/claim_repair.py`, `widening_problem` in `src/answer_generation.py`). The widened passage must contain the original, add at most 300 characters (600 in all), and be an exact passage of the same item. The usual deterministic checks and a second support check still apply.
- **Measured** in `2026-11-26-repair-v2`, a single run on 25 questions (`docs/evaluation/answers-v0-results.md`):
  - held-apart claims fell from 26 to 15, and outcomes were unchanged (21/25);
  - 34 widenings were proposed: 22 confirmed, 7 not confirmed, 5 refused by the cap;
  - Art. 37(4) «Nei casi diversi da quelli di cui al paragrafo 1» was confirmed in a24 and not confirmed in a15. The Art. 33(4) case from the live demo is not in the benchmark.
- **Owner's decisions (2026-11-26):**
  - **The cap on the added text was raised to 350 characters** (`claim-repair-v2.1`). This was done after the 300-character cap refused the Art. 30(5) exception (+329) in a07 and a24; the cap was not set in advance at 350.
    - Re-run on a07 and a24 (`2026-11-26-repair-v2-cap350`).
    - In a24 the widening was confirmed.
    - In a07 it passed the cap, but the rewrite left the exception out of its own text and was not confirmed.
  - **Widenings that add text the claim states beyond a condition are accepted.** These were 9 of the 22 confirmed in `2026-11-26-repair-v2`.
    - The prompt asks for conditions only, and this cannot be checked mechanically.
    - The guarantee is the same for every widening: an exact passage of the same provision, containing the original quotation, within the cap, and confirmed by the support check.
- **Still open:**
  - variance is not measured;
  - a refused widening has no fallback (TD-071).

### TD-071 · A refused widening drops the rewrite, with no fallback to a narrower one
- **Kind:** Observed · **Priority:** Low · **Status:** Open
- **Evidence:** `2026-11-26-repair-v2`, a08 C11 (GDPR Art. 9(2)).
  - The repair pass widened two quotations of the claim. One added 402 characters, so the cap refused the rewrite.
  - Repair v1 had narrowed the same claim, and the support check had confirmed it.
  - So a08 has one claim fewer in the answer than with repair v1 (12 to 11).
- **Behaviour:** when the cap or another mechanical check (`widening_problem` in `src/answer_generation.py`) refuses a widened quotation, the whole rewrite is dropped and the original claim stays held apart. There is one repair round, so nothing falls back to a narrower rewrite on the original quotations.
- **Impact:** a correct claim may stay out of the answer. The failure is safe: nothing unsupported enters the answer.
- **Follow-up:** either:
  - on a refused widening, ask once for a narrower rewrite on the original quotations; or
  - let the model return both a widened and a narrowed rewrite, and keep the narrowed one when the widening is refused.

### TD-072 · A direct answer is withheld if any one of its basis claims fails
- **Kind:** Observed · **Priority:** Medium · **Status:** Open
- **Evidence:** `2026-11-26-direct-answer`, a20 ("Si possono trasferire dati personali verso un paese terzo senza una decisione di adeguatezza?").
  - The direct answer, "yes", rests on four claims: C1 (GDPR Art. 44), C2 (Art. 46), C5 (Art. 49) and C7 (Art. 49(1), second subparagraph).
  - C7 was rated partially supported, and the repair pass did not confirm it.
  - Art. 46 alone (C2, supported) supports "yes", but the direct answer was withheld and a20 became `answer_limited`. Its value would have matched the expected one.
- **Behaviour:** `_direct_answer` (`src/answer_generation.py`) shows a direct answer only if every claim it rests on is SUPPORTED and in the main answer. The model links every claim it considers relevant, not only the ones the answer needs.
- **Impact:** a correct direct answer is withheld, and the question is scored as a partial answer. The failure is safe: nothing unsupported is shown.
- **Follow-up:** let the model designate a minimal sufficient basis: the claims that alone establish the direct answer, apart from the ones that only add context. The direct answer would then be withheld only if a claim of that basis fails. Whether the basis is sufficient would still not be checked mechanically.

### TD-073 · Code Art. 140-bis is cited without its rule that the remedies are alternative
- **Kind:** Observed · **Priority:** Medium · **Status:** Open
- **Evidence:** a live answer of 2026-12-01 on `legal-rag-live.onrender.com` ("quale è la definizione di dato personale, cosa devo fare per essere tutelato…"), as reported by the owner; live answers are not saved.
  - The answer cites Privacy Code Art. 140-bis only for "reclamo o ricorso": the data subject may lodge a complaint with the Garante or bring the matter before a court (paragraph 1).
  - It leaves out the rest of the same article («Forme alternative di tutela»). Under paragraph 2, a complaint cannot be lodged if the court has already been seised for the same matter between the same parties. Under paragraph 3, lodging the complaint bars a further court action between the same parties on the same matter, save for Art. 10(4) of d.lgs. 150/2011.
- **Impact:** for a person asking what to do to be protected, this is the decisive point: choosing one remedy can close the other. Every statement in the answer is correct, and the checks see nothing wrong, because none of them looks for a rule of a cited article that the answer leaves out.
- **Follow-up:** not fixed now (owner's decision, 2026-12-01). Whether paragraphs 2 and 3 reached the model as evidence has not been investigated. Consider a benchmark question whose core rows are Art. 140-bis(2) and (3).

### TD-074 · Generation states a rule twice, as a source statement and as an inference
- **Kind:** Observed · **Priority:** Low · **Status:** Open
- **Root cause:** generation writes a source statement and an inference on the same words. The support check confirms the first and rates the second partially supported; the repair pass restates the second, often with a widened quotation, and both end up in the main answer.
- **Evidence:** a live answer of 2026-12-01, in which three statements appeared twice (reported by the owner; live answers are not saved), and 28 distinct pairs in the saved runs (`docs/evaluation/answers-v0-results.md`, section «Redundant claims»).
- **Mitigation (2026-12-01):** `redundant_claims` (`src/answer_generation.py`) drops a claim that repeats another on the same provisions. The owner accepted its extra condition (2026-12-01): the dropped claim adds no number, negation or limiter, and at most 25% new content words.
- **What remains:**
  - **The rule removes only part of the repetitions:** 12 of the 28 pairs. Some of the others are repetitions it leaves (a08 C10.2, a25 C3.1, a10 C2); the rest say something else on the same words.
  - The 25% was chosen after inspecting the saved pairs, not set in advance, and the share alone does not separate the two kinds: the negation and limiter condition is needed as well.
  - Whether it drops the three pairs of the live answer has not been verified.
- **Follow-up:** a prompt-level fix, in which generation does not restate a source statement as an inference. It would change the generation prompt, so it would need a new measured run. Not planned now.

## Risks and questions for later phases

### TD-041 · Reranking: real model runs; suitability and input limits unverified
- **Kind:** Risk · **Priority:** Medium · **Status:** Open
- **Observed on 2026-11-06** (development machine, Windows 11, CPU; model revision `1427fd652930e4ba29e8149678df786c240d8825`, see TD-028):
  - The default `RERANKER_MODEL` exists, downloads (470 MB of weights, 123 s, no certificate error) and loads from the local cache. The opt-in `test_real_model_smoke` in `tests/test_reranking.py` passed with `HF_HUB_OFFLINE=1`: finite and repeatable raw scores, not all equal, valid reranked order with first-stage provenance kept.
  - Timings across four runs of the test that day: importing the model library 18–25 s; loading the model 2.5–6.4 s; scoring 3 short passages 0.03–0.04 s; scoring 20 passages of about 1,200 characters 1.7–2.4 s.
  - The model's input limit is 512 tokens. A 5,999-character test passage was 1,210 tokens with the query and still got a finite score; that the tail is ignored is library behaviour and was not checked.
- **Questions still open:**
  - Does the model suit Italian legal text? Nothing measured; needs the TD-015 benchmark.
  - How often do real chunks exceed 512 tokens together with a query (compare TD-022)?
  - Is the CPU cost acceptable at the configured candidate count in a real pipeline?
  - The download did not hit the TD-038 certificate obstacle on 2026-11-06; whether that holds elsewhere is unknown.
- **Depends on:** TD-015.

### TD-042 · Generation: token budget, citations and provenance
- **Kind:** Risk · **Priority:** Medium · **Status:** Open
- **Questions:**
  - `CONTEXT_TOKEN_BUDGET` is in tokens, but chunk sizes are in characters and no tokenizer is tied to the LLM.
  - Citations need a title and an exact location; the title is missing from chunks (TD-004).
  - Should overlapping chunks be de-duplicated before they enter the context?
- **Depends on:** TD-004.

### TD-043 · Abstention thresholds need calibrated scores
- **Kind:** Risk · **Priority:** High (abstention is a core requirement of the spec) · **Status:** Open
- **Evidence:** BM25 scores depend on the corpus and the query. Dense scores are bunched (TD-021) and are returned for every query (TD-026). The fused RRF score depends only on ranks (TD-051). None of the three is a probability.
- **Questions:** Can a threshold on either score, on the fused rank, or on a reranker score separate answerable from unanswerable questions? This needs unanswerable queries in the benchmark.
- **Depends on:** TD-015, TD-021, TD-026, TD-051.

### TD-044 · Temporal filtering has no data to work on
- **Kind:** Confirmed · **Priority:** Medium · **Status:** Open
- **Evidence:** Effective dates exist only if a sidecar supplies them (TD-004). No document has one. `UNDATED_SOURCE_POLICY` is unused.
- **Follow-up:** Decide how dates will be supplied for the real corpus before building "as of" filtering.
- **Depends on:** TD-002, TD-004.

### TD-045 · Privacy and untrusted text in generation
- **Kind:** Risk · **Priority:** High (a spec safeguard, not yet designed) · **Status:** Open
- **Evidence:** No LLM code exists. The default provider is `mock`. The spec requires explicit approval before confidential text is sent to an external model, and requires treating retrieved text as untrusted.
- **Questions:** How is approval recorded? How are instructions inside retrieved passages kept from steering the model? What is logged?

## Resolved

### TD-030 · Dense and hybrid modules import a private helper
- **Kind:** Confirmed · **Priority:** Low · **Status:** Resolved in the refactoring before Phase 6
- **Evidence:** `src/dense_retrieval.py` and `src/hybrid_retrieval.py` both had `from src.retrieval import _format_passage`.
- **Resolution:** The function is now the public `format_passage` in `src/retrieval_common.py`, with its body unchanged, and the three search CLIs import it from there. No module in `src/` imports a private name from another.
- **Verified by:** `tests/test_retrieval_common.py`: tests that pin the formatter's exact output, written and run against the old function before it was moved, and `test_no_source_module_imports_a_private_name_from_another`, which fails if such an import returns. The output of the three search CLIs on the synthetic fixture was byte-identical before and after.

### TD-040 · Hybrid retrieval: fusion and comparison questions
- **Kind:** Risk · **Priority:** High · **Status:** Resolved in Phase 5 (design questions answered; what remains is tracked elsewhere)
- **Questions raised before Phase 5, and their outcome:**
  - *How should a BM25 list that can be shorter than k be fused with a dense list that is always full?* With rank-only RRF over fixed candidate depths; a list contributes nothing for chunks it lacks. The side effects are recorded in TD-052.
  - *Is `RRF_K=60` appropriate?* Still unknown. It is in use but untuned (TD-049).
  - *`method_ranks` and `method_scores` were never set.* `reciprocal_rank_fusion` now sets them for every fused result, and tests check them.
  - *The three retrievers must be compared on the same benchmark and k.* The evaluator accepts `bm25`, `dense` and `hybrid` with one dataset, the same metrics and the same report format (tested). The comparison itself still needs a benchmark (TD-015) and care with result counts (TD-017).
- **Verified by:** `tests/test_hybrid_retrieval.py`.

### TD-046 · Okapi IDF scored real matches zero or negative
- **Kind:** Confirmed · **Priority:** High · **Status:** Resolved in Phase 3
- **Evidence:** With `rank_bm25.BM25Okapi`, a word in half the chunks scored 0, and a chunk matching two query words could rank below one matching one.
- **Resolution:** Commit `704e581`. `_PositiveIdfBM25` in `src/retrieval.py` makes the default IDF always positive. The original behaviour remains available as `positive_idf=False`.
- **Verified by:** Seven passing tests in `tests/test_retrieval.py`, including `test_zero_idf_regression`, `test_negative_idf_regression_okapi_inverts_the_ranking`, `test_negative_idf_regression_positive_idf_ranks_the_fuller_match_first`, and the two hand-computed formula tests.

### TD-047 · Search output could crash on characters the console cannot show
- **Kind:** Confirmed (mechanism reproduced; fix tested for one of three CLIs) · **Priority:** Low · **Status:** Resolved for the search, evaluation and dense CLIs
- **Evidence:** On Windows with output piped, printing a search result that contains characters outside cp1252 raises `UnicodeEncodeError`. The crash was first seen in a development probe script during Phase 3, not in a released CLI: the guard was added before the BM25 CLI was committed.
- **Resolution:** `sys.stdout.reconfigure(errors="replace")` in the BM25 search CLI (commit `704e581`), the evaluation CLI (`3e7e6f6`) and the dense search CLI (`5942160`).
- **Verified by:** `test_cli_module_entry_point_handles_non_console_characters` runs the BM25 search CLI as a subprocess on such text. A manual check during review confirmed that the same output without the guard crashes and with it does not. The evaluation and dense CLIs have the guard but no dedicated test.
- **Remaining:** The ingestion CLI has no guard (TD-006).

### TD-048 · A unit test attempted a real model download
- **Kind:** Confirmed (recorded during development, not reproducible from the repository) · **Priority:** Medium · **Status:** Resolved in Phase 4B
- **Evidence:** Registering the `dense` retriever made `test_unknown_retriever_is_rejected`, which used `"dense"` as its unknown name, construct a real `DenseRetriever`. In that development run the suite took about 100 seconds and the test failed with an `OSError` from the model download; nothing was downloaded.
- **Resolution:** Commit `5942160`. The test uses the name `"no-such-retriever"`, and the autouse fixture `no_model_downloads` in `tests/conftest.py` sets `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` for every test.
- **Verified by:** `pytest --setup-show` shows the fixture applied to an unrelated test, and the default suite now runs in about 3 seconds. No test asserts the offline environment directly.

## Maintenance policy

- **Update at the end of every phase.** Add what the phase revealed, with its evidence. Mark each new item Confirmed, Observed, Hypothesis, Opportunity or Risk.
- **Review before every commit.** Check whether the change resolves, worsens or adds an item, and update the file in the same commit.
- **Record outcomes.** When an item is fixed, set its status to Resolved, say in which phase or commit, and move it to the Resolved section. When it is set aside, set Deferred and give the reason.
- **Keep IDs stable.** Never renumber or reuse an ID. New items take the next number.
- **Evidence over opinion.** Do not add an item without a code reference, a reproduced behaviour, or a recorded observation. Do not claim a retrieval-quality improvement without benchmark results.
- **Registering is not fixing.** Fixes are made in their own changes, not while editing this file.
