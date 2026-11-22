# MARC21 Format for Bibliographic Data & Cataloging Technical Processing Field Guide
> **Application:** Perbadanan Perpustakaan Awam Pulau Pinang (PPAPP) / Koha Integrated Library System  
> **Course:** Industrial Training (IML310)  
> **Relevance:** Station 1 (Cataloging & Classification) & Final Report Chapter 2

---

## 📚 Core MARC21 Bibliographic Tags in Public Library Automation

```
 Tag   Indicator 1/2   Field Name & Subfield Coding
──────────────────────────────────────────────────────────────────────────
 020   ##              International Standard Book Number (ISBN)
                       $a ISBN-13 / ISBN-10  $c Price / terms of availability
 082   04              Dewey Decimal Classification Number (DDC 23)
                       $a Classification schedule number  $2 Edition (23)
 090   ##              Local Call Number (PPAPP Shelf Location Code)
                       $a Class number  $b Item cutter number  $c Copy no.
 100   1#              Main Entry — Personal Author
                       $a Surname, Forename  $d Birth/Death dates  $e relator
 245   10              Title and Statement of Responsibility
                       $a Title proper  $b Subtitle  $c Statement of responsibility
 250   ##              Edition Statement ($a e.g., 2nd ed.)
 264   #1              Publication, Distribution (RDA Provider)
                       $a Place of publication  $b Publisher name  $c Publication date
 300   ##              Physical Description
                       $a Extent (pages/vols)  $b Illustrations  $c Dimensions (cm)
 650   #0              Subject Added Entry — Topical Term (LCSH / Sears)
                       $a Main topical heading  $x General subdivision  $y Chronological
 700   1#              Added Entry — Personal Co-Author / Contributor
                       $a Name of secondary contributor  $e relator term
```

---

## 🏛️ Koha ILS Cataloging Protocol at PPAPP
1. **Copy Cataloging (Z39.50 Search):** Querying National Library of Malaysia (PNM) and Library of Congress (LOC) Z39.50 servers before initiating manual cataloging.
2. **Authority Control Verification:** Cross-checking author personal names and Malay royal/hereditary titles (*Tengku, Syed, Dato'*) against the National Authority File.
3. **Item Barcoding & RFID Encoding:** Generating unique 14-digit accession barcodes and encoding high-frequency (13.56 MHz) RFID tags for automated circulation kiosks.
