# Contributing

Bug reports and pull requests are welcome.

**Reporting a wrong or missed contact:** open an issue with the exact piece of description text and what you expected. Replace real emails and phone numbers with made-up ones.

**Making a change:**

```bash
pip install -r requirements.txt pytest ruff
pytest
ruff check .
```

Extraction rules live in `scraper.py`. If you change one, add an example to `tests/test_extract.py`, using made-up contact details.
