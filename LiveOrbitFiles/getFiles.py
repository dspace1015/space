import requests

urls = [
[
    "ISS.tle",
    "https://n2yo.com/satellite/?s=25544"
],
[
    "Tianhe.tle",
    "https://n2yo.com/satellite/?s=48274"
],
[
    "SATGUS.tle",
    "https://n2yo.com/satellite/?s=62713"
],
[
    "HST.tle",
    "https://n2yo.com/satellite/?s=20580"
],
[
    "GOES18.tle",
    "https://www.n2yo.com/satellite/?s=51850"
],
[
    "GOES19.tle",
    "https://www.n2yo.com/satellite/?s=60133"
]
]

def searchForInList(x,y):
    i = 0
    while(i<len(y)):
        if(y[i:i+len(x)]==x):
            return i
        i += 1
    return -1
        
i = 0
res = []
#Thanks to n2yo.com website for the tle files:
while(i<len(urls)):
    res = requests.get(urls[i][1]).text
    j = searchForInList("\"tle\">\r\n<pre>\r\n",res)+15
    txt = res[j:j+140]
    print(urls[i][0]+":")
    print("")
    print(txt)
    file = open(urls[i][0],mode="w")
    file.write(txt)
    file.close()
    i += 1


input("Press any key to close")
