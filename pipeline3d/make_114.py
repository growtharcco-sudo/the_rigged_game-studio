"""captions, spec and rule check for 114"""
import json,sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); sys.path.insert(0,R+'/pipeline'); I='114_weird_poker_liars_poker'; O=R+'/queue/'+I+'/'; tm=json.load(open(O+'timing.json')); d='2027-01-02'
ig='''Weird Poker: Liar's Poker. This poker game has no cards. You play it with the money in your pocket, and you are allowed to lie.

How it works: everybody hides one dollar bill. The 8 digits of the serial number are your hand.

You make a claim, like three 7s. That counts all the bills together, not only yours. The next player must go higher or call you a liar. When everybody calls you a liar, the bills come out.

If the 7s are there, everybody pays you. If not, you pay all of them.

The math: you hold three 7s and claim five. The other 2 bills hide 16 digits, and you need 2 more 7s. The chance is about 49 in 100, almost a coin flip.

The legend: the famous book about Wall Street says a boss offered his trader one hand for a million dollars. The trader said make it ten, and the boss walked away.

Animated in 3D with AI narration. The money is made up.

Education only. Not gambling advice. 18+

Could you lie with a straight face?

#theriggedgame #poker #liarspoker #wallstreet #bluff'''
yt='''Weird Poker: Liar's Poker, the bluffing game with no cards. Each player hides one dollar bill, and the eight digits of its serial number are the hand. You claim how many times a digit appears on all the bills together. The next player must bid higher or challenge. When everybody else challenges, the bills are shown. If the claim is true, everybody pays the bidder. If not, the bidder pays everybody.

Bids go up by more of a digit, or the same count of a higher digit. The 1 ranks highest, then 0, then 9 down to 2.

The math: you hold three 7s and claim five. The other two bills have 16 digits, and we treat each one as random, so each is a 7 one time in ten. The chance of at least two 7s is 1 - 0.9^16 - 16 x 0.1 x 0.9^15, about 49 in 100.

The Wall Street story comes from the 1989 book Liar's Poker by Michael Lewis. Some people in finance doubt it ever happened.

Education only. Not gambling advice. 18+ AI narration, 3D animation. The banknotes shown are invented.

Sources:
\u2022 Wikipedia, "Liar's poker"
\u2022 Gambiter, "Liar's poker"

The Rigged Game: how casinos really work. Instagram: @the_rigged_game

#Poker #WallStreet #Shorts'''
S=lambda n,u:{'name':n,'url':u,'fetched':d}
spec={'id':I,'series':'Weird Poker','look':'pipeline3d/shots_114.py','voice':'am_liam','speed':1.0,'phrases':tm['phrases'],'cover':{'kicker':'WEIRD POKER','big':'LIAR\'S POKER','sub':''},
'sources':[S("Wikipedia: Liar's poker","https://en.wikipedia.org/wiki/Liar%27s_poker"),S("Gambiter: Liar's poker","https://gambiter.com/poker/Liars_poker.html")],
'math':[{'expr':'2*8','expect':16,'note':'digits on the other two bills'},{'expr':'5-3','expect':2,'note':'sevens still needed'},{'expr':'round(100*(1-.9**16-16*.1*.9**15))','expect':49,'note':'chance of two or more sevens in 16 random digits'},{'expr':"'73717049'.count('7')",'expect':3,'note':'sevens on your bill'}],
'post':{'slot':'day','post_at':'2027-01-14T13:00:00+05:30','instagram_caption':ig,'youtube_title':"Liar's Poker: The Poker Game With No Cards",'youtube_description':yt}}
json.dump(spec,open(O+'spec.json','w'),indent=1,ensure_ascii=False); json.dump(spec['post'],open(O+'post.json.draft','w'),indent=1,ensure_ascii=False)
spec['scenes']=[{'els':[{'at':-1}]}]; import make_reel; make_reel.check_spec(spec); print('rules ok')
