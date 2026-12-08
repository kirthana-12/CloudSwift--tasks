import os
import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

MODEL = "gemini-embedding-001"
CACHE_FILE = "faq_embeddings.npy"

faqs = [
    {"category": "Account", "question": "How can I reset my forgotten password?",
     "answer": "Visit the CloudSwift password reset portal, enter your registered email address, and follow the instructions sent to your email."},
    {"category": "Account", "question": "What should I do if my account is locked?",
     "answer": "Wait for the temporary lock period to end or contact the IT support team to verify your identity and unlock your account."},
    {"category": "Account", "question": "How do I enable two-factor authentication?",
     "answer": "Open your account security settings, select two-factor authentication, and follow the instructions to connect an authenticator application."},
    {"category": "VPN", "question": "How can I connect to the company VPN?",
     "answer": "Install the approved VPN client, enter your company credentials, and connect to the CloudSwift corporate VPN server."},
    {"category": "VPN", "question": "Why are my VPN credentials not working?",
     "answer": "Check your username and password, verify that your account is active, and contact IT support if the VPN authentication problem continues."},
    {"category": "Network", "question": "Why is my internet connection very slow?",
     "answer": "Restart your router, check your network connection, disconnect unnecessary devices, and contact network support if the issue continues."},
    {"category": "Network", "question": "How do I connect my laptop to office Wi-Fi?",
     "answer": "Select the official CloudSwift office Wi-Fi network and enter your authorized network credentials."},
    {"category": "Server", "question": "What should I do when the company server is down?",
     "answer": "Check the internal service status page, report the outage to IT support, and wait for the infrastructure team to restore the service."},
    {"category": "Server", "question": "How can I request access to a company server?",
     "answer": "Submit a server access request through the IT service desk with your employee details and business justification."},
    {"category": "Email", "question": "Why am I unable to send or receive emails?",
     "answer": "Check your internet connection, verify your email account settings, check your mailbox storage, and contact email support if needed."},
    {"category": "Email", "question": "How can I recover my company email password?",
     "answer": "Use the company password recovery portal to reset your email password or contact IT support for assistance."},
    {"category": "Software", "question": "What should I do if a company application keeps crashing?",
     "answer": "Restart the application and your computer, check for available updates, and report the error message to the software support team."},
    {"category": "Software", "question": "How can I request installation of new software?",
     "answer": "Submit a software installation request through the IT service desk. The IT team will review and approve the request."},
    {"category": "Hardware", "question": "Why is my office printer not printing?",
     "answer": "Check the printer power, paper supply, ink or toner, network connection, and print queue. Contact hardware support if it still fails."},
    {"category": "Hardware", "question": "Why is my laptop overheating?",
     "answer": "Close unnecessary applications, ensure ventilation openings are clear, avoid blocking cooling fans, and contact hardware support if overheating continues."},
    {"category": "Security", "question": "What should I do if I receive a suspicious email?",
     "answer": "Do not click links or download attachments. Report the suspicious message to the CloudSwift security team immediately."},
    {"category": "Security", "question": "What should I do if my computer shows a malware warning?",
     "answer": "Stop interacting with suspicious files, disconnect from the network if instructed by security policy, and immediately contact the security team."},
    {"category": "Billing", "question": "How can I get a copy of my CloudSwift service invoice?",
     "answer": "Log in to the billing portal, open the invoices section, select the required billing period, and download your invoice."},
    {"category": "Billing", "question": "Why was my service payment declined?",
     "answer": "Check your payment method, available balance, card details, and bank restrictions. Contact the billing team if the payment continues to fail."},
    {"category": "Support", "question": "How can I raise a technical support ticket?",
     "answer": "Open the CloudSwift IT service desk, select create ticket, describe your technical problem, and submit the request."},
]

def generate_faq_embeddings():
    """Embed all FAQs (cached to disk so we don't re-call the API every run)."""
    if os.path.exists(CACHE_FILE):
        cached = np.load(CACHE_FILE)
        if cached.shape[0] == len(faqs):
            print(f"Loaded {len(faqs)} cached FAQ embeddings.")
            return cached

    print(f"Generating embeddings for {len(faqs)} FAQs...")
    texts = [f"Question: {f['question']}\nAnswer: {f['answer']}" for f in faqs]

    response = client.models.embed_content(
        model=MODEL,
        contents=texts,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
    )
    embeddings = np.array([e.values for e in response.embeddings])
    np.save(CACHE_FILE, embeddings)
    print(f"Generated {len(embeddings)} embeddings (dim={embeddings.shape[1]}).")
    return embeddings


def generate_query_embedding(question):
    response = client.models.embed_content(
        model=MODEL,
        contents=question,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
    )
    return np.array(response.embeddings[0].values)

def cosine_similarity(a, b):
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return 0.0 if denom == 0 else float(np.dot(a, b) / denom)


def search_faq(question, faq_embeddings, top_k=3):
    q_emb = generate_query_embedding(question)
    scored = [
        {"faq": faqs[i], "similarity": cosine_similarity(q_emb, emb)}
        for i, emb in enumerate(faq_embeddings)
    ]
    scored.sort(key=lambda r: r["similarity"], reverse=True)
    return scored[:top_k]

def keyword_overlap(question, faq_question):
    """Shared words between query and FAQ question, to show matching is semantic."""
    stop = {"the", "a", "an", "i", "my", "me", "is", "to", "do", "how", "can",
            "what", "why", "if", "of", "and", "or", "in", "it", "am", "are",
            "when", "should", "get", "not", "for", "with"}
    clean = lambda s: {w.strip("?.,!'\"").lower() for w in s.split()} - stop
    return clean(question) & clean(faq_question)


def display_results(question, results):
    print("\n" + "=" * 70)
    print(f"QUESTION: {question}")
    print("=" * 70)
    for rank, r in enumerate(results, start=1):
        faq = r["faq"]
        shared = keyword_overlap(question, faq["question"])
        print(f"\n#{rank}  [{faq['category']}]  similarity = {r['similarity']:.4f}")
        print(f"   FAQ:    {faq['question']}")
        print(f"   Answer: {faq['answer']}")
        print(f"   Shared keywords: {sorted(shared) if shared else 'none'}")

TEST_QUESTIONS = [
    "I cannot remember my login password. How can I get back into my account?",
    "I'm working remotely but cannot access the company's private network.",
    "All the company services seem unavailable. Is there a server problem?",
    "The money was not accepted when I tried to pay my subscription.",
    "Someone sent me a strange message with a link. Is it safe to open?",
    "My computer is getting really hot and the fan is screaming.",
    "I need a PDF of what I owe for last month.",
]

def run_tests(faq_embeddings):
    print("\nRUNNING SEMANTIC SEARCH TESTS")
    for q in TEST_QUESTIONS:
        display_results(q, search_faq(q, faq_embeddings))

def main():
    faq_embeddings = generate_faq_embeddings()
    run_tests(faq_embeddings)

    print("\n\nASK YOUR OWN QUESTION (type 'exit' to quit)")
    while True:
        question = input("\n> ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question:
            print("Please enter a question.")
            continue
        display_results(question, search_faq(question, faq_embeddings))


if __name__ == "__main__":
    main()