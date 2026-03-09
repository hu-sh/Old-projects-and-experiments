import configparser
from menu import Menu

import subprocess
from alive_progress import alive_bar
import requests

class Parser:
    def __init__(self):
        self.__filename = ""
        self.__parser = configparser.ConfigParser()
        self.__open = False
    
    def readFile(self, name):
        self.__filename = name
        self.__parser.read(name)
        self.__open = True
    
    def writeToFile(self):
        if not self.__open:
            return

        with open(self.__filename, "w") as config:
            self.__parser.write(config)

    def addSection(self, section):
        self.__parser[section] = {}
    
    def addKey(self, section, key, value):
        self.__parser[section] = {key : value}
    
    def readValue(self, section, key):
        return self.__parser[section][key]






if __name__ == "__main__":
    menu = Menu("ANIME DOWNLOADER", ["Download an episode", 
                                     "Choose the anime website",
                                     "Exit"])

    websites = {"Dreamsub":"https://dreamsub.cc/anime/"}
    
    parser = configparser.ConfigParser()
    parser.read("config.ini")
    #parser["Default"] = {   "website" : "https://dreamsub.cc/anime/",
    #                       "anime": ""}
    #with open("config.ini", "w") as config:
    #    parser.write(config)
    
    wsite = parser["Default"]["website"]

    print("\033c")
    menu.show()
    scelta = menu.setChoice()

    while scelta!=3:
        if scelta == 1:
            name = "one-piece"
            cmd = """curl -s "https://dreamsub.cc/anime/""" + name + "/" + str(1) + """" | sed -n 's/<a class="dwButton".*href="//p' | sed 's/".*//' | sed -n 1p"""

            ps = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            link = ps.communicate()[0]

            r = requests.get(link, stream=True)
            n_chunks = r.headers.get('content-length')
            chunks = r.iter_content(chunk_size=1024)

            with open("prova.mp4", "wb") as f: 
                n_chunks = n_chunks
                with alive_bar(int(n_chunks)) as bar:
                    for chunk in chunks:
                        bar()
                        f.write(chunk)
                

        else:
            print("")
        

        print("\033c")
        menu.show()
        scelta = menu.setChoice()

