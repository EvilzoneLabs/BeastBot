# -*- coding: utf8 -*-
"""
reddit.py  EZbot reddit module
Copyright 2015, http://evilzone.org

Licensed under the Evilzone Forum License.
EZbot: https://evilzone.org
"""
import ConfigParser
import ircFunc
import mainFunc
import errorhandling

import json
import random
import requests


def init():
    config = ConfigParser.ConfigParser()
    config.read('conf/beastbot.conf')
    config.set('Modules', 'reddit', 'loaded')
    config.set('Functions', 'reddit', 'reddit.reddit')
    config.set('Functions', 'dealwithit', 'reddit.dealwithit')

    with open('conf/beastbot.conf', 'wb') as configfile:
        config.write(configfile)

init()

def reddit(line, irc):
	"""Scrapes reddit for sweet subreddits."""
	message, username, msgto = ircFunc.ircMessage(line)
	techlist = ['dailyscripts', 'programming', 'learnprogramming', 'webdev', 'netsec', 'compsci', 'coding', 'TechnologyPorn', 'networking']
	try:
		if message[1]:
			subred = message[1].strip()
	except IndexError as e:
        	subred = random.choice(techlist)

	try:
		msg, nsfw = getreddit(subred)
		if nsfw:
			ircFunc.ircSay(msgto, '{0}:PM!'.format(username), irc)
			ircFunc.ircSay(username, '{0}'.format(msg), irc)
		else:
			ircFunc.ircSay(msgto, '{0}'.format(msg), irc)
	except (KeyError, ValueError) as e:
		ircFunc.ircSay(msgto, '{0}: Sorry mate, we don\'t have that subreddit.'.format(username), irc)
	except:
		ircFunc.ircSay(msgto, '{0}: You broke the bot you moron. Hope you are happy and have an orgasm!'.format(username), irc)

def dealwithit(line, irc):
	"""
	!dealwithit
	"""
	message, username, msgto = ircFunc.ircMessage(line)
	subred = 'dealwithit'
	try:
		msg, nsfw = getreddit(subred)
		if nsfw:
			ircFunc.ircSay(msgto, '{0}:PM!'.format(username), irc)
			ircFunc.ircSay(username, '{0}'.format(msg), irc)
		else:
			ircFunc.ircSay(msgto, '{0}'.format(msg), irc)
	except (KeyError, ValueError) as e:
		ircFunc.ircSay(msgto, '{0}: Faggotron, Deal with it.', irc)
	except:
		ircFunc.ircSay(msgto, '{}: You broke the bot you moron. Hope you are happy and have an orgasm!'.format(username), irc)

def getreddit(subred):
	res = requests.get('http://www.reddit.com/r/%s/.json?limit=100'%(subred), headers={'User-Agent': 'NSFWFTW'});
	data = res.json()['data']['children']
	pos = random.randint(0, len(data)-1)
	message = '[%d/100] /r/%s: %s'%(pos+1, subred, data[pos]['data']['url'])
	nsfw = data[pos]['data']['over_18']
	return message, nsfw
