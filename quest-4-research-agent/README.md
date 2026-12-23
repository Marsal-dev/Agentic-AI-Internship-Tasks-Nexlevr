# Business research agent

Takes a business name, searches public web pages and writes a 1-page brief: what they sell, customers, online presence and 3 growth ideas, with citations.

## Run
```powershell
python -m pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python research.py "Daraz, Pakistan"
```
The brief is saved in `briefs/`. Search uses DuckDuckGo (`ddgs`, no key) and Gemini's free tier.

## Steps
1. Run 5 searches and read up to 12 pages.
2. Gemini drafts claims, each with a source number and an exact quote.
3. The code checks the quote really appears in that source. Claims that fail are listed as UNVERIFIED.
4. Gaps are listed as UNKNOWN. Growth ideas are labelled as suggestions.

## Limits
A matching quote shows the text is on the page, not that the page is right or fully supports the claim. Open the sources before using a brief. Some sites (often Instagram and Facebook) block page reading.
