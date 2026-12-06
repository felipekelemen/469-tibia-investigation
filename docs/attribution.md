# Sources and assignments

- Arturo Ornelas: https://github.com/arturoornelasb/tibia-bonelord-469-cipher — MIT; corpus, map v7, claimed solution and reproduced validator.
- s2ward and collaborators: https://github.com/s2ward/469 — corpus, alignments and track collection; we do not assign MIT license to upstream content without specific license.
- Kim de Amorim Lage: https://github.com/kimlage/tibia-469-cipher-casestudy — MIT with NOTICE for third-party materials; tokenized streams and row table 0 employed with assignment.
- Tibia and her books/dialogues: CipSoft GmbH. Reproduction of small textual sources for research, without claim of authorship or affiliation.
- Tibia Wiki BR, TibiaSecrets, historical files: links, hashes, collection dates and HTTP conditions in data/historical_sources/manifest.json. View docs/history.md for the actual reach of accessible sources.
- English reference: Lewis Carroll, Alice's Adventures in Wonderland, Project Gutenberg; text and metadata in data/english_reference. Auxiliary punctuation material, not pair cipher/plaintext.
- Lexical evaluation of the sixth round: Frances Hodgson Burnett, *The Secret Garden*; P.G. Wodehouse, *My Man Jeeves*; L. Frank Baum, *The Wonderful Wizard of Oz*; J.M. Barrie, *Peter Pan*. Full Project Gutenberg sources, with preserved terms/heads, URLs and hashes in `data/word_validator_reference/SOURCES.json`. Training and qualification have separate roles; they are not translations of Tibia.
- Segmentation Qualifications of the Seventh Round: Robert Louis Stevenson, *Treasure Island*, and Jack London, *The Call of the Wild* (V1); Lucy Maud Montgomery, *Anne of Green Gables*, and Joseph Conrad, *The Secret Agent* (V2). Project Gutenberg, preserved full sources and terms. URLs, roles and hashes in `data/raw_parser_reference/SOURCES.json` and `data/raw_parser_reference_v2/SOURCES.json`. Used for synthetic ciphers with known answers, no translation pairs of 469.
- Ninth round metadata audit: Arturo's small snapshots, no commit fixed in `sources/manifest.json`, preserved in `data/metadata_reference/arturo/` with MIT license. Book digits continue Tibia/CipSoft material. Tibia Wiki BR provided indexed textual corroboration; TibiaCams provided metadata and a blocked playback attempt. Sources, method and limits on `docs/round9.md`; no client or renderer asset was redistributed.
- Tenth round: the external input of Kharos was obtained from the compilation of s2ward fixed and corroborated in Tibia Wiki BR, indicated review 403186. Numeric snapshot in `data/external_source_reference/`, with compilation credit and Tibia/CipSoft; MIT license is not assigned to these data. The references of Baum/Barrie of the sixth round were reused only as structural controls of the parser, with this exhibition declared. NPCs/interviews sources and limits in `data/source_review_round10.json`.

- Twelfth round: Bacca Chewie, article *The Hellgate’s Averages* (TibiaSecrets,20/5/2024), motivated the comparison of histograms, independently recalculated. The sequence of *Your True Colour* is official Tibia/CipSoft material, news 1975, question 10; we only conserved 21 digits and metadata, without republishing the article or treating alternatives as translation. The wiki provided numerical transcription of ID22 and assigned location; access and limits on `data/source_review_round12.json`.

- Fourteenth round: topic of amadheus in forum.tibia.org.pl, citing Avarion, preserved by the Internet Archive; public comments of the TORG of 2009/2010/2016; Commodoro tutorial; Tibia Wiki BR file history and image hosted by s2ward. Only metadata and numerical snippets are published. Full pages and images remain local; their contents do not receive the license of our code. Dates and limits in `docs/round14.md`.

The exact commits and hashes of the three repositories are in sources/manifest.json. Complete captures of third-party pages are maintained only locally; enough metadata to locate and audit references are versioned.

## 15 Round

The 15 round reuses the corpora, English references and inventory of NPCs already assigned in this file. The new algebraic constructions and implementations are from the project; filling in passwords with BEHOLDER/BONELORD is not assigned to CipSoft or community authors as a real algorithm. Additional sources of discovery and its limits are in [round15_source_notes.json](../data/round15_source_notes.json). No integral page or image capture has been added to the distribution.

## 16 Round

Numerical transcripts and their sources are those of the versioned inventory, originating per group preserved in `data/round16_numeric_groups.json`. Chayenne does not integrate the dictionary of this round. Baum and Barrie have been reused in dictionary segmentation controls provided without new Tibia semantic data. The decodeability test uses the classical Sardinas–Patterson algorithm; the implementation with witnesses and binary codec are the original code of the project. Book context in the certificates are not corrections of the statements.

## 17 Round

Oscar Wilde, *The Picture of Dorian Gray* (Gutenberg 174), and Edith Wharton, *The Age of Innocence* (Gutenberg 541), enter as new sources of segmentation qualification, with the true hidden vocabulary. Full texts, terms, URLs and hashes are in `data/segmentation_reference/`. Baum/Barrie are only development in this round; previous roles remain documented. BPE and unigram models are classic techniques; the code of this experiment and the certificates built are original to the project. No new parallel Tibia number/English text has been obtained or inferred from these references.

## 18 Round

The restrictions solver, the generation of numerical controls and the parses census are original implementations of the project. The controls do not contain English prose. The actual transcripts reuse the inventory and the already versioned assignments. The public discovery consulted Tibia Wiki pages and TibiaSecrets articles; URLs, access and limits are contained in `data/source_review_round18.json`. The Bonelord Tome page is a report by your artist, not a encryption specification. No full third-party page or image was redistributed in this round.

## 19 Round

A public discussion in Reddit indicated the paste Mn 5FspPT as a technical table possibly related to the photo attributed to official Facebook. We publish only standard numerical facts, URLs and hashes, without the original file, complete pages or images. The historical origin and function of the columns were not authenticated. The two images indicated by s2ward represent the same photo; community orientation and transcription are not independent observations. Hidden digits remain masked.

Chayenne's search for the border of speech mechanically reproduces a statement already published in the kimlage study. Transcriptions and corpus have the attributions of the existing inventory; the relationship is not presented as a new semantic discovery. The two experiments and controls are project implementations. Sources and limits in `data/source_review_round19.json` and `docs/round19.md`.

## 20 Round

Unalteredly reused the Gutenberg texts and attributions of Burnett, Wodehouse, Baum and Barrie in `data/word_validator_reference/`. The separation of authors between lexicon and fixtures is explicit; the same authors have already been used in previous rounds, and the excerpts may overlap. No English text from Tibia was added to the lexicon. Numerical transcripts come from the existing canonical inventory. Community sources consulted and limits appear in `data/source_review_round20.json`; alleged translations were not used as true labels. Solvers and controls are project implementations.

## 21 Round

We reused the transcriptions and Gutenberg texts already assigned in previous rounds. There was no new external capture or new English parallel text. The modular sum model with periodic key and ciphertext feedback is a conventional cryptographic family specified as hypothesis; its implementation, solver, controls and equivalent optimizations are in the project. The NumPy library is already part of the versioned dependencies.

## 22 Round

Reutilized the Gutenberg texts and the lexicon assigned in the rounds 20–21, canonical transcripts and exactly the 38 Chayenne controls of the round 21. There was no new external semantic source. Trie, subset automaton and finite search for keys are classic techniques; C++17 implementation and verifiers are project code. The BY/ME and AHEAD/READ analysis is a later certificate of ambiguity of these codecs, without claiming translation of the language 469.


## 23 Round

CMU Pronouncing Dictionary, Carnegie Mellon University and contributors, [cmusphinx/cmudict](https://github.com/cmusphinx/cmudict), commit `74790861f652b15e4ac49015a90074ad62a27690`. The snapshot includes the dictionary, list of phonemes/symbols, README and original license, with complete warnings in `data/cmudict_reference/LICENSE` and hashes in `SOURCE.json`. The license allows redistribution with preservation of warnings and exemptions. This material does not receive the MIT license of the project code. It is not Tibia parallel text.

Standardization of spellings, removal of tonic accents and operational silabification are documented transformations of the project. BONELORD was added only as hypothetical spelling requested by the user; we did not invent its pronunciation. Numerical texts continue those of the inventory previously assigned.
