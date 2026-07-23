# Contributing

Contributions are welcome for new papers, metadata corrections, scientific applications, datasets, and reproducibility resources.

## New paper checklist

- The paper primarily studies graph domain adaptation or a clearly adjacent graph transfer setting.
- The title, authors, year, venue, and status are verified.
- The URL points to an official proceedings page, OpenReview, or arXiv record.
- `status` is one of `accepted`, `preprint`, `submitted`, or `withdrawn`.
- The task level and adaptation setting are specified.
- Scientific application claims are evidence-based.
- `last_verified` uses `YYYY-MM-DD`.

## Application evidence levels

- **Direct:** the work explicitly formulates and evaluates a scientific task as GDA.
- **Adjacent:** the work uses graph-based domain adaptation but is not part of the standard GDA benchmark literature.
- **Opportunity:** a proposed research direction, not an established result.

## Validation

```bash
python scripts/validate_catalog.py
```
