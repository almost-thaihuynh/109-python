watchlist = [
    {"title": "Stranger Things", "genre": "Sci-Fi", "watched": False},
    {"title": "The Office", "genre": "Comedy", "watched": True},
    {"title": "Breaking Bad", "genre": "Drama", "watched": True},
    {"title": "The Last of Us", "genre": "Action", "watched": False}
]

print(watchlist) # verifying it works

print("\n--- Full Watchlist ---\n")
def show_all(): # created function to call all show later
    for show in watchlist: # Loop variable in watchlist
        print(f"Title: {show["title"]} | Genre: {show["genre"]}") # print items
show_all() #call function to print

print("\n--- Pending Watchlist ---\n")
def show_pending(): # created fuction to call pending list
    for show in watchlist: # loop variable in watchlist
        if show["watched"] == False: # if statement to compare list items
            print(f"Title: {show["title"]} | Genre: {show["genre"]}")
show_pending() #calling function to print pending list