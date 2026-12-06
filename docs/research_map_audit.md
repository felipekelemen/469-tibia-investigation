# Audit of the Deep Research Historical Maps track

**The suggested source does not allow you to extract object IDs or quantities of skulls.** We inspect the [tibiamaps/tibia-historical-map-data](https://github.com/tibiamaps/tibia-historical-map-data) repository in the `8885f3f3fb103cd47f8944df77f06868ee025d5d` commit through the GitHub API. The root contains only 7.3,7.4,7.5,7.7 eREADME versions. The 7.7 folder contains 16 files `floor-00-map.png` to `floor-15-map.png`: minimalmap layers.  There are no folders 8.60–8.70, database of objects, item IDs or stack counts in this snapshot.

[Automap format guide](https://tibiamaps.io/guides/map-file-format) distinguishes color pixels, path cost, and markers; [Modern PNGs guide](https://tibiamaps.io/guides/minimap-file-format) describes the same representation of minimap. This serves for geometry, location, and topology of areas, not to recover inventory of objects per cell. A sprite and its definition in the client also do not provide the original state of objects placed in a room. Client files do not equal an authorial map with positions, stacks, and quantities.

The README assigns the 7.7 PNGs to leaked official files, but **the derivation does not automatically include those source files**. We have neither acquired nor audited this material. The objective suggested by Deep Research—extract object IDs, positions and stack accounts from that repository—must be corrected before investing in download or parser. We don't listen to all commits/forks; this conclusion is about the snapshot examined.

## Chronology: primary sources and their limitations

The search recovered indexed text from the official domain for [Content Fixes and Changes,23/08/2010](https://www.tibia.com/news/?id=1437&subtopic=newsarchive), which announces Beholder→Bonelord and makes the known allusion. Direct access returned 403. This result strengthens the official origin of the previously preserved date only via wiki in our research; it does not demonstrate change of matrix.

Also indexed text of the official announcement [Major Game Update8.7,08/12/2010](https://www.tibia.com/news/?id=1557&subtopic=newsarchive) was located. It establishes the release date, but the indexed body consulted **does not mention Hellgate or skulls**. Hellgate's association to the 8.7 reform appears in the [Community chronology](https://tibia.fandom.com/wiki/Updates). Therefore the formulation that the primary announcement proves the specific reform of the matrix is too strong. [official teaser dated 11/11/2010](https://www.tibia.com/news/?id=1525&subtopic=newsarchive) mentions bonelords residences in Drefia and Necropolis; this does not itself identify the room, count or date of the skull edition.

Between 23/08 and 08/12 there **107 days**, and not simultaneity. Even this interval separates two general events; it will only be matrix change interval if an independent source demonstrates when the matrix has changed.

## Viable historical experiment

Search capture/dating video before 23/08/2010, between 23/08 and 08/12, and after 08/12; register version, coordinates, camera, coverage of each cell, possibility of mobile objects and skulls hidden behind pillars. If there is authorized and authenticable map extract **with objects**, compare cells per item ID specific version and quantity, documenting format. Minimaps remain location auxiliaries, do not prove the counts.

URLs, version IDs, access states and limits are in `results/research_map_audit.json`.  This audit changes source planning; it does not execute another cipher or provides translation.
