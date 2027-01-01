"""captions, spec and rule check for 110"""
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,R+'/pipeline'); I='110_weird_poker_seven_card_stud'; O=R+'/queue/'+I+'/'; tm=json.load(open(O+'timing.json')); d='2027-01-02'
ig='''Weird Poker: Seven Card Stud. Long before Texas Hold'em, this monster was one of the most popular poker games in America.

How it works: you get 2 cards face down and 1 face up. Then 3 more face up, and the last one face down. There are no shared cards, and your best 5 of 7 play.

So everybody can see 4 of your 7 cards. And you can see theirs.

The crazy part: 8 players need 56 cards, but the deck only has 52. If nobody quits and the cards run out, everyone shares one last card.

The trap: you hold 4 hearts with 1 card to come, and 9 hearts are left. But if 5 of them are already face up in front of 3 other players, your chance drops from about 26 in 100 to about 12 in 100.

Animated in 3D with AI narration.

Education only. Not gambling advice. 18+

Did your family ever play this one?

#theriggedgame #poker #sevencardstud #dinosaur #cardgames'''
yt='''Weird Poker: Seven Card Stud, the dinosaur of poker. Before Texas Hold'em took over, it was one of the most popular poker games in the United States. There are no shared cards: each player gets two cards face down, four face up, and a last one face down. The best five of seven play.

The crazy part: eight players need 56 cards, and a deck has 52 (dealers also burn a few cards). Usually enough players fold. If the cards still run out, one shared card is dealt in the middle for everyone.

The math: you hold 6 cards, 4 of them hearts, against 3 players who each show 4 cards. You have seen 6 + 12 = 18 cards, so 34 are unseen. If none of the face up cards were hearts, 9 of those 34 would help you, about 26 in 100. If 5 hearts are already showing, only 4 of 34 are left, about 12 in 100.

Education only. Not gambling advice. 18+ AI narration, 3D animation.

Sources:
\u2022 PokerNews, "Seven-Card Stud Poker Rules"
\u2022 Wikipedia, "Seven-card stud"

The Rigged Game: how casinos really work. Instagram: @the_rigged_game

#Poker #CardGames #Shorts'''
S=lambda n,u:{'name':n,'url':u,'fetched':d}
spec={'id':I,'series':'Weird Poker','look':'pipeline3d/shots_110.py','voice':'am_liam','speed':1.0,'phrases':tm['phrases'],'cover':{'kicker':'WEIRD POKER','big':'SEVEN CARD STUD','sub':''},
'sources':[S('PokerNews: Seven-Card Stud Poker Rules','https://www.pokernews.com/poker-rules/seven-card-stud.htm'),S('Wikipedia: Seven-card stud','https://en.wikipedia.org/wiki/Seven-card_stud')],
'math':[{'expr':'2+4+1','expect':7,'note':'two down, four up, one down'},{'expr':'8*7','expect':56,'note':'cards for eight players'},{'expr':'13-4','expect':9,'note':'hearts you do not hold'},{'expr':'52-6-3*4','expect':34,'note':'cards you have not seen'},{'expr':'round(100*9/34)','expect':26,'note':'chance with no hearts showing'},{'expr':'round(100*4/34)','expect':12,'note':'chance with five hearts showing'}],
'post':{'slot':'day','post_at':'2027-01-13T13:00:00+05:30','instagram_caption':ig,'youtube_title':'Seven Card Stud: The Dinosaur of Poker','youtube_description':yt}}
json.dump(spec,open(O+'spec.json','w'),indent=1,ensure_ascii=False); json.dump(spec['post'],open(O+'post.json.draft','w'),indent=1,ensure_ascii=False)
spec['scenes']=[{'els':[{'at':-1}]}]; import make_reel; make_reel.check_spec(spec); print('rules ok')
