# Fourteenth round: historical sources of matrices

**No translation was found.** There is now an archived attestation of the old table in 2008. Reports attributed to 2009 and 2010 April describe appearance change and the visible block of the later layout, before the August renaming of 2010. This weakens the proposed coincidence, but does not identify the actual date of the change or all historical counts.

## earlier matrix: written source preserved in 2008

The CDX index provided captures of two pages of the same topic, both in 26/12/2008: [3 page](https://web.archive.org/web/20081226112707id_/http://forum.tibia.org.pl:80/showthread.php?t=265100&page=3) and [47 page](https://web.archive.org/web/20081226112712id_/http://forum.tibia.org.pl:80/showthread.php?t=265100&page=47). The complete bodies were received and their SHA-1 on the basis 32 coincide exactly with the CDX digests. The extraction recovers:

```text
3 1 6 1
1 2 1 1
1 1 3 1
4 6 1 1
```

The pages repeat the same first post, attributed to 10/3/2008, that cites a previous community observation. **It is a single written attestation, preserved in two pages; they are not two independent observations of the game.** It demonstrates that this table circulated before renaming. It does not demonstrate that the state of the map, in a given session of 2008, had these counts.

The first archived response examined, with timestamp of March 2008, had HTTP 200, but was a login/permit warning. It was not used as topic content. The distinction between valid response and relevant evidence was preserved; no login was made.

The full bytes of the pages are local, outside of Git. We publish URLs, hashes, CDX records and only the numerical snippet, without republishing the texts.

## Reports prior to renaming

A [message currently dated 9/8/2009](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-46.html#post3485811) says that the appearance of the matrix had changed after an update and that not all skulls remained visible. It does not provide a complete table nor a date of the event; its current date assignment does not authenticate a body of
2009. It's an appearance report, not an old measurement of all stacks.

More specifically, the Shoq [post dated 10/4/2010](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-58.html#post4148484) shows the visible block:

```text
1 1 1
1 3 6
1 1 4
```

This assigned date precedes 23/8/2010 in **135 days**. The current text also shows edition in April 2010. We did not get an archived copy of that comment prior to renaming, so we did not promote it authenticated historical capture. The patch date remains the anchor already audited in sources of [Bonelord](https://tibia.fandom.com/wiki/Bonelord); no new primary ad was recovered in this round.

In [11/4/2010 discussion](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-59.html), there is correction of an apparent count from five to six and explicit uncertainty in the lower stack. The final record presented by shoq has the shape:

```text
1 1 1 1
1 3 6 1
1 1 4 1
4 ? 1 1     ? >= 5, segundo o participante
```

This is a table assigned to a participant, not our measurement. We did not replace `?` with 6. A later publication, dated from 2016, uses 5 in this position, but its two attachments returned 404; it does not solve the actual amount or time of any change.

If the April reports correctly preserve the observed state, the visible layout had already changed **before** the name Bonelord. This contradicts the simple temporal association between the two matrices and the two names. There may still be hidden pile adjustments on other dates. We did not conclude that the later complete table, including the lower stack of six, was already confirmed in April 2010.

## Exact partial block match

We compared the nine transcribed numbers of April with each candidate matrix, allowing all eight rotations/reflections and the four contiguous clippings 3×3 within 4×4. There is no English score or automatic recognition of quantities in the image.

|Candidate|Positions compatible with the reported block|
|---|---:|
|Supplied earlier matrix|0|
|Supplied later matrix|1|
|2016 variant with lower 5|1|

The old incompatibility is especially simple: any 3×3 clipping from your 4×4 grid includes the 2 number inside, missing from the reported block. This also applies after rotations/reflections. On the other hand, the partial block does not differentiate the later variants with 5 or 6 in the lower cell not observed.

## The determinant does not authenticate dubious counts

We reproduced an algebraic observation of the discussion, with independent code. Define the positions questioned as:

```text
M(x,y) = 1 1 1 1
         1 3 x 1
         1 1 4 1
         4 y 1 1
```

**`det M(x,y) = −18` for any x and y.** The `x` symbol used by the participant for the bottom stack corresponds to our `y`; the names here serve only to distinguish the two positions.

A symbolic expansion by the 24 permutations cancels all variable terms, leaving only −18. Numerical verification by cofactors, previously implemented and maintained intact, agrees with the 121 pairs of 0 to 10. The general proof comes from the symbolic coefficients, not from this sampling.

You can also subtract the first line from the others and expand by the last column: the determinant becomes the negative of `det[[0,2,x−1],[0,0,3],[3,y−1,0]]`, i.e. −18.

Total entries are `22+x+y`. A sum of 34 requires x+y=12, without determining the pair; if x=6 is already confirmed, then y=6. The constant determinant does not choose these values or certify the complete matrix. We do not use this ambiguity to adjust new keys to English.

## Two images inspected, dates with different papers

We obtained and examined the [Hellgate Misterio02.jpg](https://www.tibiawiki.com.br/wiki/Arquivo:Hellgate_Misterio02.jpg) file and the [image used by s2ward](https://user-images.githubusercontent.com/25346191/160277253-fe60dbf6-00f9-48fc-bcea-1f3bf004c9d0.png).  Both show the room with lava and bone barriers. Partial view does not provide reliable counting of all 16 cells or LOOK messages that solve each stack; we do not extract a complete key from them.

|Registration|Available date|Role of that date|
|---|---|---|
|Public wiki history|1/1/2014|Upload assigned by server; an input returned|
|Same JPEG, HTTP header|12/3/2015|Last-Modified file served|
|PNG hosted at GitHub|27/3/2022|Last-Modified HTTP|
|Effective capture in the game|Unknown|It should not be replaced by any of the above|

The SHA-1 of the JPEG received coincides with the information in the wiki history, linking the bytes to the queryed entry. This does not provide a client version, session date or origin sufficient to authenticate the author status.

The tutorial found with publication in 30/4/2010 has edition assigned to 29/8/2010, after renaming; its linked map returned 404. It did not provide a usable capture prior to the patch.

## What has been established and what remains open

- **Demonstrated as documentary history:** the old table is contained in archived 2008 payloads with integrity conferred on the CDX.
- **Circumstantial evidence contrary to coincidence:** reports attributed to 2009/Abril of 2010 already speak of change and describe the posterior block.
- **Mathematically demonstrated:** the reported block is incompatible with earlier matrix, and −18 does not identify the two counts questioned.
- **Opened:** real date of change, all quantities, possible change of books at the same time and cryptographic role of the matrix.

We did not delimit the change as occurred between 2008 and 2010: the source of 2008 is a table quote, not an observation dated from the map yet old. We also did not find a new certified number/English pair or translation algorithm. The temporal hypothesis lost support; it was not replaced by another causal link without evidence. The four main deliveries remain open.

## Collection and reproduction

27 explicit HTTP collections were preserved: 21 returned 200, three 404 and three 503. Among the 200 there is a permission notice, distinguished from content. Archivistic queries of broader scope remained in 503; empty lists and unavailability do not prove no other catch.

```sh
make round14
make test
# With the original local captures, recheck bytes and extraction:
python scripts/history_round14_build.py --check
```

The offline verifier repeats algebra, grid comparison, and consistency of source records. If local bodies are present, it also recalculates their hashes and extracts the data again. In clone/backup without these bodies, it explicitly informs that it has not reread HTML or images.

`history_source_fetch.py` allows optional collections in new batches, with timeout, size limit and preservation of previous ones. We do not republish the full pages or images in Git. URLs, date papers, hashes and results are in `data/history_round14_sources.json`, `data/history_round14_http_manifest.json` and `results/history_round14_analysis.json`.
