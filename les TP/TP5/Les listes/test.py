import webbrowser
import requests

def search_exam_resolution(query):
    """
    Searches for exam resolutions using Google (or another search engine) 
    and opens the results in a safe browser.

    Args:
        query (str): The specific query related to the exam resolution (e.g., "maths final exam resolution syllabus 2024").
    """

    # 1. Construct the search URL
    # Using Google as the default search engine.
    search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"

    print(f"Searching Google for: '{query}'...")

    try:
        # 2. Optional: Use requests to potentially scrape the top result for more direct info
        response = requests.get(search_url, timeout=10)
        response.raise_for_status() # Raise HTTPError for bad responses (4xx or 5xx)

        print("Search successful. Opening results in default web browser...")

        # 3. Open the URL in the default web browser
        webbrowser.open(search_url)

        print("---")
        print(f"Browser opened to: {search_url}")
        print("The results page is now open. You can manually review the links for exam resolutions.")

    except requests.exceptions.RequestException as e:
        print(f"Error during web request: {e}")
        print("Falling back to opening the search URL directly.")
        webbrowser.open(search_url)

    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # --- Configuration ---

    # 1. Define your search query here. Be specific!
    # Examples:
    # "physics final exam papers 2023 resolution"
    # "advanced calculus exam blueprint and answers"
    # "online course exam resolution guide"

    exam_query = input("Enter the specific query for the exam resolution: ")

    if exam_query:
        # Run the search and open the browser
        search_exam_resolution(exam_query)
    else:
        print("No query provided. Exiting.")