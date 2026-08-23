# Bioinformatics Data Processor

A Python pipeline that batch-processes a list of genes, cross-referencing NCBI and UniProt to validate and report on each one.

## What it does

Given a list of gene names, this project:

* Fetches gene data from the NCBI Entrez API (gene ID lookup)
* Fetches protein data from the UniProt REST API (protein name, organism, sequence length)
* Cross-validates the two sources and assigns each gene a status — success, partial, or failed
* Generates both a detailed JSON report and a quick-glance text summary
* Handles network errors and timeouts per-gene, so one failed lookup doesn't stop the batch

## Why I built this

After building the Bio API Explorer as a single-lookup tool, I wanted practice handling a whole *batch* of genes at once — reading input from a file, looping through API calls reliably, and designing a validation layer that combines two independent data sources into one confidence level per gene.

## Project structure

├── main.py         # Entry point — reads genes.txt, runs the pipeline, writes reports
├── fetcher.py      # NCBI Entrez and UniProt API clients
├── validator.py    # Cross-checks NCBI/UniProt results, assigns status
├── reporter.py     # Writes gene_report.json and gene_summary.txt
├── genes.txt       # Input list of gene names, one per line

## What I learned

* Designing a validation layer that combines two independent, unreliable data sources into a single confidence status
* Structuring a batch pipeline: read input → loop → fetch → validate → aggregate → report
* Adding rate-limit delays between API calls to stay within usage policies
* Separating concerns across fetcher, validator, and reporter modules rather than one monolithic script

## How to run it

python main.py

Reads gene names from `genes.txt` and writes `gene_report.json` (full results) and `gene_summary.txt` (summary counts) to the project folder.

## Example

Fetching TP53...
done.
Fetching BRCA1...
done.

`gene_summary.txt`:

total genes processed: 8
success 7
partial 1
failed 0

## Possible improvements

* Add a CLI flag to pass a custom gene list file
* Add retry logic for transient network failures instead of marking as failed immediately
* Add caching so repeated runs don't re-hit the APIs for unchanged genes
