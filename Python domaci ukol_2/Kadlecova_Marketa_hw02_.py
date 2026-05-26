# Napište skript, který přečte obsah souboru netflix_titles.tsv obsahující filmy a převede je do seznamu
# slovníků, který uloží do JSON souboru hw02_output.json. Z každého řádku vás budou zajímat pouze
# následující údaje:
# PRIMARYTITLE (název)
# DIRECTOR (seznam režisérů)
# CAST (seznam herců)
# GENRES (seznam žánrů)
# STARTYEAR (rok vydání)
import csv
import json

movies = []

with open("netflix_titles.tsv", "r", encoding="utf-8") as file:
          reader = csv.DictReader(file, delimiter="\t")
          for netflix in reader:
                  movie = {
                          "title": netflix["PRIMARYTITLE"], 
                          "directors":
                netflix["DIRECTOR"].split(", ") if netflix["DIRECTOR"] else [], 
                            "cast":netflix["CAST"].split(", ") if netflix["CAST"] else[],
                                "genres": netflix["GENRES"].split(", ") if netflix["GENRES"] else [],
                                "decade": (int(netflix["STARTYEAR"]) // 10 * 10 if netflix["STARTYEAR"] else None, 
                                )                                    
                  }
                  movies.append(movie)
                  with open("hw02_output.json", "w", encoding="utf-8") as output:
                    json.dump(movies, output, 
                  ensure_ascii=False, indent=2)
                    
startyear = int(netflix["STARTYEAR"]) if netflix["STARTYEAR"] else None

movie = {
       "title":netflix["PRIMARYTITLE"], 
       "directors":
       netflix["DIRECTOR"].split(", ") if 
       netflix["DIRECTOR"] else [], 
       "cast": netflix["CAST"].split(",") if
       netflix["CAST"] else [],
       "genres":netflix["GENRES"].split(", ") if
       netflix["GENRES"] else [], 
       "decade": int(netflix["STARTYEAR"]) // 10 * 10 if netflix["STARTYEAR"] else None,

}
                                                                                                                                                              