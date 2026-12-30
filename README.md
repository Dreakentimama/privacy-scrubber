# Privacy Scrubber

**Hide private details before you send text to an AI.**

It swaps emails, phone numbers, card numbers, IP addresses and names you list for placeholders, then puts them back in the reply.

![Privacy Scrubber screenshot](screenshot.png)

Left is your text, right is what is safe to send. The table shows what was hidden. All sample details are made up.

## How it works

```
your text  ->  find private data  ->  placeholders  ->  AI  ->  put details back
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/privacy-scrubber.git
cd privacy-scrubber
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Add a name to the list at the top.
2. Paste an AI reply containing `[EMAIL_1]` in the bottom box.
3. Break it: type `jane at example dot com`. It is not hidden.

## What is in the folder

| File | What it does |
|---|---|
| `scrub.py` | Finds and restores |
| `app.py` | The web page |
| `fixtures/sample.txt` | Sample text |

## Data format

`scrub(text, names)` returns the clean text and a `{placeholder: original}` dictionary.

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- Only simple patterns. Addresses, ID numbers and unlisted names get through.
- Unusual spellings are missed.
- Always read the result before sending it.
