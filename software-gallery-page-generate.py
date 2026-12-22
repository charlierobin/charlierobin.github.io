# usage because I will forget ...

# Terminal ...
# cd to site directory
# python3 software-gallery-page-generate.py

# if certificate error, go to python3 install dir, run Install Certificates.command

import json
import urllib.request
from html import escape
from datetime import datetime

USERNAME = "charlierobin"

TEMPLATE = "software-gallery-template.html"
OUTPUT = "software-gallery.html"

START = "<!-- PROJECTS START -->"
END = "<!-- PROJECTS END -->"

# fetch all my repositories
# max number of items per page is 100
# so try to handle multi-pages (although I only have just over 70 repos at the moment?)

repos = []
page = 1

while True:

    url = (
        f"https://api.github.com/users/{USERNAME}/repos"
        f"?per_page=100&page={page}"
    )

    request = urllib.request.Request(
        url,
        headers = { "User-Agent" : "GitHub-Projects-Generator" }
    )

    with urllib.request.urlopen( request ) as response: batch = json.load( response )

    if not batch: break

    repos.extend( batch )
    
    page = page + 1

# sort alphabetically by name

repos.sort( key = lambda r: r[ "name" ].casefold() )

# generate the HTML list

items = []

for repo in repos:

    name = escape( repo[ "name" ] )
    url = escape( repo[ "html_url" ], quote = True )

    items.append( f'            <li><a href="{url}">{name}</a></li>' )

project_list = "\n".join( items )

# get the template

with open( TEMPLATE, "r", encoding = "utf-8" ) as f: html = f.read()

# if html.count( START ) != 1 or html.count( END ) != 1: raise ValueError( "Missing or duplicated markers" )

start = html.index( START ) + len( START )
end = html.index( END )

# if end < start: raise ValueError( "Project markers are in the wrong order" )

# insert into template page ...

html = html[ :start ] + "\n" + project_list + "\n            " + html[ end: ]

html = html.replace( "<!-- COUNT -->", str( len( repos ) ) )
html = html.replace( "<!-- TIMESTAMP -->", datetime.today().strftime( '%Y-%m-%d %H:%M:%S' ) )

# save finished page

with open( OUTPUT, "w", encoding = "utf-8" ) as f: f.write( html )

print( f"Generated {OUTPUT} with {len( repos )} repositories" )
