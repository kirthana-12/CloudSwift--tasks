# Day 05 - Semantic FAQ Search with Gemini Embeddings

Search 20 CloudSwift support FAQs across 10 categories using everyday language. The Python script ranks the three closest matches and displays the stored answers.

## Example

One of the seven built-in questions is *"My computer is getting really hot and the fan is screaming."*

A relevant FAQ is *"Why is my laptop overheating?"* The script reports **no shared keywords** for this pair. The embedding model can still connect "getting really hot" with "overheating" because it represents meaning as a vector of numbers.

## Run in PowerShell

Start in the `CloudSwift-tasks` repository root. You need Python, an internet connection and a Gemini API key.

1. Create a virtual environment if you do not already have one.

   ```powershell
   python -m venv .venv
   ```

2. Activate the environment and install the packages listed in [requirements.txt](requirements.txt).

   ```powershell
   .\.venv\Scripts\Activate.ps1
   Set-Location .\day-05
   python -m pip install -r requirements.txt
   ```

3. Check that the repository's root `.env` file contains your key. Replace the placeholder below with your own key and keep the file out of Git.

   ```dotenv
   GOOGLE_API_KEY=your_api_key_here
   ```

4. From `day-05`, run [semantic_search.py](semantic_search.py).

   ```powershell
   python semantic_search.py
   ```

The script runs seven sample searches before opening the interactive prompt. Try `I need a PDF of what I owe for last month.` and check whether the invoice FAQ appears in the top three. Type `exit` or `quit` to stop.

## How the search works

| Step | What the script does |
| --- | --- |
| Load settings | `python-dotenv` loads the API key for the Google Gen AI SDK (`google-genai`). |
| Prepare FAQs | `gemini-embedding-001` embeds each question and answer together using `RETRIEVAL_DOCUMENT`. NumPy saves the vectors locally. |
| Embed the query | The same model converts each user question into a vector using `RETRIEVAL_QUERY`. |
| Rank matches | NumPy calculates cosine similarity between the query and every FAQ. Higher scores rank first. |
| Show results | Each result includes its rank, category, similarity score, FAQ question, stored answer and shared keywords. |

Shared keywords help explain the results. They do not affect the ranking. A similarity score is not a confidence percentage. The script always returns three matches, even for unrelated questions, so check the answers for relevance.

## How the cache works

On the first run, the script saves the FAQ vectors to `faq_embeddings.npy` in the working directory. On later runs, it reuses them if the number of FAQs is unchanged. The seven sample questions and each new query still call the Gemini API.

**After editing or reordering FAQs, or changing the embedding model**, remove the generated cache from `day-05` and run the script again. The cache check only counts rows, so it can miss those changes.

```powershell
Remove-Item -LiteralPath .\faq_embeddings.npy
python semantic_search.py
```

Keep the generated cache out of Git by adding `day-05/faq_embeddings.npy` to the repository's `.gitignore`.
