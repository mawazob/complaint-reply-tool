## Complaint Reply Tool

A web app that turns a customer complaint into a polite, professional reply draft. Built for small businesses in Nairobi (shops, courier services, Airbnbs and restaurants) that receive complaints on WhatsApp and want to respond well without spending time writing each reply.

**Live demo:** https://complaint-reply-tool-1rw2.onrender.com/

*Note: the demo runs on a free hosting plan, so the first load after a quiet spell can take up to a minute.*

### How it works

1. Paste a customer complaint into the text box.
2. Click **Generate Reply**.
3. Get a draft reply on the same page, ready to copy and send.

The reply thanks the customer, acknowledges the issue, apologises without blaming anyone, offers one clear next step, and avoids over-promising. Where it needs a detail it doesn't have (like a customer name), it leaves a placeholder such as [customer name].

### Examples

**Customer worried about a scam**

<img src="screenshots/mpesa-scam-worry.png" alt="Reply to a customer who suspects a scam" width="500">

**Very short tone**

<img src="screenshots/tone-very-short.png" alt="Very short tone example" width="500">

### Built with

- Python and Flask (backend)
- OpenAI API, using the Responses API
- Plain HTML and JavaScript (frontend)
- Render (hosting)

### Run it locally

1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python -m venv venv` then `source venv/bin/activate`
3. Install the packages: `pip install -r requirements.txt`
4. Create a file called `.env` with your OpenAI key:
   ```
   OPENAI_API_KEY=your-key-here
   ```
5. Start the app: `python app.py`
6. Open http://127.0.0.1:5000

### Settings

- **Model:** change the `MODEL` line near the top of `app.py` to switch the OpenAI model.
- **Reply style:** edit the `INSTRUCTIONS` text in `app.py` to change the tone or rules.
- **API key:** stored in `.env` locally and as an environment variable on Render. It is never committed to the repo.

### Deployment

Deployed as a Render Web Service connected to this repo.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variable: `OPENAI_API_KEY`

## Author

Built by Brian Mawazo at [Amoiti.com](https://amoiti.com).