---
name: decode-format
description: Use to read a file format with no documentation, such as an old export, a save file, a log or a device file you own.
---

# Decode a file

1. Check whether it is already known: first bytes, extension, strings inside, public format lists. It is often a zip, SQLite, JSON or a common format with a new name.
2. Collect several samples. The best are pairs where you changed **one** thing in the program and saved again.
3. Compare the pairs byte by byte. What moved is the field.
4. Look for the usual parts: magic number, version, counts, offsets, text length before text, dates, checksum. Try both byte orders.
5. Compressed or scrambled data looks random. Try known compression. If it is encrypted, stop and look for an official export.
6. Write a small reader as you learn. It must refuse sizes and offsets that make no sense, since a broken file should never crash it.
7. Prove it: read every sample, write one back and compare it with the original.

Return the field table (offset, size, type, meaning, how sure), the reader, the test files and the bytes nobody can explain yet.
