import os
from google import genai
from serpapi import GoogleSearch


client = genai.Client(api_key="AIzaSyA3UCNHRRgLgOtD6TrPEgtgZaf7znunAaQ")
serpapi=GoogleSearch({"api_key":"15ca607d76194625efe9c896aeb7aa8ee7f564e1428ca5c9c909f3cf84ed6f67"})


def tool_use_generate_and_enhance(prompt, model="gemini-2.0-flash"):
    # ✅ Initialize Gemini client

    # ✅ Build search query
    search_query = f"Latest news on {prompt}"

    # ✅ SerpAPI parameters
    params = {
        "engine": "google",
        "q": search_query,
        "api_key": "15ca607d76194625efe9c896aeb7aa8ee7f564e1428ca5c9c909f3cf84ed6f67"
    }

    # ✅ Execute Google Search
    search = GoogleSearch(params)
    results = search.get_dict()

    organic_results = results.get("organic_results", [])

    # ✅ Extract titles + snippets
    extracted_info = "\n".join(
        f"- {item.get('title')}: {item.get('snippet')}"
        for item in organic_results[:5]
    )

    # ✅ Build final prompt for Gemini
    final_prompt = f"""
Act as an AI Agent that combines reasoning + tool results.

Topic: {prompt}

Here are relevant Google search results:
{extracted_info}

Now produce a structured, factual, enhanced response with:
- Summary
- Key Advancements
- Latest News
- Real-World Applications
- Future outlook
"""

    # ✅ Generate enhanced response
    response = client.models.generate_content(
        model=model,
        contents=final_prompt
    )

    return response.text


# ✅ Test the agent
prompt = "Block Chain"
print(tool_use_generate_and_enhance(prompt))
