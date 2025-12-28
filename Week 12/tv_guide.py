import requests

def main():
    query = input("Enter show name: ")
    url = f"https://api.tvmaze.com/search/shows?q={query}"
    response = requests.get(url)

    if response.status_code != 200:
        print("Error fetching data.")
        return

    data = response.json()

    if not data:
        print("No shows found.")
        return

    show = data[0]["show"]
    name = show.get("name", "N/A")
    premiered = show.get("premiered", "N/A")
    summary = show.get("summary", "N/A")

    print(f"Name: {name}")
    print(f"Premiered: {premiered}")
    print(f"Summary: {summary}")

if __name__ == "__main__":
    main()
