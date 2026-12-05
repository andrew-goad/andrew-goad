# Public disclosure boundary

Public editions carry selected leadership explanations, approved excerpts and the technical source/output evidence needed to understand the demonstrations. Complete working conversations are excluded from this edition and preserved as private audit evidence.

[Selected leadership evidence](https://andrew-goad.github.io/portfolio/ai-evidence.html) · [Human-in-the-Loop account](https://andrew-goad.github.io/portfolio/ai-evidence.html#hitl) · [When the Chat Ends account](https://andrew-goad.github.io/portfolio/ai-evidence.html#chat-ends)

The next public tree must exclude the exact working-collection directories `Chat_History/` and `docs/project_history/`, including their readers, search indexes, metadata and attachments. The publishing guard checks these named path segments and direct text link targets, including URL-encoded targets. It does not reject ordinary analytical account/daily/source histories, narration transcripts or captions. Those remain part of the technical and accessible experience.

Curated material is not an assertion that the full conversation is public, nor that a selected excerpt proves every claim in an earlier source. Case-specific technical claims retain their SQL, policy snapshots, recorded outputs and stated limitations. Original licenses, notices and third-party terms remain in force.

Run `python3 -B tools/check_conversation_boundary.py --root .` on the complete proposed tracked tree, then include `--artifact <assembled-public-folder>` for the final publication artifact. Existing numerical, link, inventory and build gates still apply. A passing check is bounded to the named collections and direct text links; inspect PDF annotations and compressed archive contents separately.

Current-tree removal and link revision do not erase older Git commits, tags, auto-generated source archives, uploaded release assets, third-party copies or existing shared links. Their disposition is separately recorded for the owner. This private P3 preparation grants no publication, deletion, history-rewrite, access or license authority.
