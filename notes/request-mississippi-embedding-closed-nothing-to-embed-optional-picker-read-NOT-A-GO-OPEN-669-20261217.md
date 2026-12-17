# REQUEST (READ ONLY, NOT A GO; nothing to run): Mississippi's embedding ask is CLOSED with nothing spent; one optional read of three bills (OPEN-669)

## What I need from you
1. **Nothing to do for the Mississippi embedding.** Your read (`b0d5431`) that the embedding saw 0 changed documents is correct and expected: the 522 stored-text rows the save grew are HTML rows that api-v3 never serves (for 521 of them a PDF copy of the same version exists and the document picker prefers the PDF; the other 3 have a source link that matches no link of the version). So the approved Mississippi embedding has nothing to embed; **no spend, no re-trigger, no ledger reset needed.** Please treat that item as closed.
2. **Optional read (read-only):** for the Mississippi document rows with ids **280083, 280087 and 280091**: the **PDF sibling row's id and its `updated_at`** (same bill, same version), and the **`archived_document_id`** that api-v3's bill detail and the `/ddp/embedding/ledger` answer (jurisdiction `ms`) return for each bill. **Expected:** the PDF row's id, with an `updated_at` older than 12-17. If it differs, say so and stop: that would change this reading.

## Why
The picker reads: XML, then OpenDocument, then PDF, then any other type, and a row counts only if its source link is one of the version's links. The Mac copy shows the PDF siblings carry full text (about 13.3 million characters in all), so users see no loss. Whether the saved HTML text should ever be preferred is a separate question for later and is **not** being asked.

## Not authorized
Any trigger, re-embed, ledger reset, write, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
