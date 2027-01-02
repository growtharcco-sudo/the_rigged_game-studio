"""voice and timing for 114: python3 pipeline3d/voice_114.py"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../pipeline'); import voice
O=H+'/../queue/114_weird_poker_liars_poker/'
P=[("This poker game has no cards. You play it with the money in your pocket, and you are allowed to lie.","This poker game|has no cards.|You play it|with the money|in your pocket,|and you are|allowed|to lie."),
("This is Liar's Poker. Wall Street traders played it, right on the trading floor.","This is|Liar's Poker.|Wall Street|traders|played it,|right on the|trading floor."),
("Everybody hides one dollar bill. The eight digits of the serial number are your hand.","Everybody hides|one dollar bill.|The eight digits|of the|serial number|are your hand."),
("Then you make a claim, like three sevens. You mean all the bills together, not only yours.","Then you make|a claim,|like|three sevens.|You mean|all the bills|together,|not only yours."),
("The next player must go higher, or call you a liar. When everybody calls you a liar, the bills come out.","The next player|must go|higher,|or call you|a liar.|When everybody|calls you|a liar,|the bills|come out."),
("If the sevens are there, everybody pays you. If not, you pay all of them.","If the sevens|are there,|everybody|pays you.|If not,|you pay|all of them."),
("Say you hold three sevens, and you claim five. The other two bills hide sixteen digits, and you need two more sevens.","Say you hold|three sevens,|and you claim|five.|The other|two bills hide|sixteen digits,|and you need|two more|sevens."),
("The chance is about forty nine in a hundred. That is a coin flip, with a straight face.","The chance|is about|forty nine|in a hundred.|That is a|coin flip,|with a|straight face."),
("One famous book says a boss challenged his trader, one hand for a million dollars. The trader said, make it ten. And the boss walked away.","One famous|book says|a boss|challenged|his trader,|one hand for|a million dollars.|The trader said,|make it ten.|And the boss|walked away."),
("So the best hand in this game is a good lie. But careful, the bull can smell every one of them.","So the|best hand|in this game|is a good lie.|But careful,|the bull|can smell|every one|of them.")]
ph=[dict(say=s,cap=c,pause=0 if i==0 else .5) for i,(s,c) in enumerate(P)]; ph[-1]['pause']=.6
for s,c in P: assert s.split()==c.replace('|',' ').split(),c
_,t,w,T=voice.synth(ph,O+'voice.wav'); json.dump(dict(phrases=ph,times=t,words=w,total=T),open(O+'timing.json','w'),indent=1)
for a,ws in zip(t,w): print(a,' '.join(f'{x}({b:.2f})' for x,b,_ in ws))
print(T)
