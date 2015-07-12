import ConfigParser
import ircFunc
import mainFunc
import urllib
import urllib2
import errorhandling
import string
import re
import htmllib

def init():
    config = ConfigParser.ConfigParser()
    config.read('conf/beastbot.conf')
    config.set('Modules', 'urlparsing', 'loaded')
    config.set('Functions', 'http', 'urlparsing.urlparse')

    with open('conf/beastbot.conf', 'wb') as configfile:
        config.write(configfile)

init()

def cleanup(string):
    parser = htmllib.HTMLParser(None)
    parser.save_bgn()
    parser.feed(string)
    return parser.save_end()

def urlparse(line, irc):
    message, username, msgto = ircFunc.ircMessage(line)
    try:
        sock = urllib2.urlopen(message[0], timeout=4)
        html = sock.read()
        sock.close()
        start = html.find('<title>') + 7
        titletest = html.find('<title>')
        titletest2 = html[titletest:]
        titletest2 = titletest2[0:7]
        if titletest2 == '<title>':
            good = True
        end = html.find('</title>', start)
        title = html[start:end]
        title = title.strip()
        if title != "" and good:
            title = title.strip()
            title = filter(lambda x: x in string.printable, title)
            title = title[0:100]
            title = cleanup(title)
            output = "Title: [ " + title + " ]"
            ircFunc.ircSay(msgto, output, irc)
    except IndexError as e:
        errorhandling.errorlog('information', e, line)
    except Exception as e:
        errorhandling.errorlog('critical', e, line)
