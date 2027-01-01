"""voice and timing for 110: python3 pipeline3d/voice_110.py"""
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../pipeline'); import voice
O=H+'/../queue/110_weird_poker_seven_card_stud/'
P=[("Long before Texas Hold'em, this monster ruled the poker table. Then, the meteor hit.","Long before|Texas Hold'em,|this monster|ruled the|poker table.|Then,|the meteor|hit."),
("This is Seven Card Stud, the dinosaur of poker. And there are no shared cards on the table.","This is|Seven Card Stud,|the dinosaur|of poker.|And there are|no shared|cards|on the table."),
("You get two cards face down, and one face up. Then three more, all face up. And the last one goes face down.","You get|two cards|face down,|and one|face up.|Then three more,|all face up.|And the|last one|goes face down."),
("So everybody can see four of your seven cards. Your best five cards play, and the other two are dinosaur food.","So everybody|can see|four of your|seven cards.|Your best|five cards|play,|and the|other two are|dinosaur food."),
("Now it gets crazy. Eight players need fifty six cards, but the deck only has fifty two. If nobody quits, you all share the last card.","Now it gets|crazy.|Eight players|need|fifty six cards,|but the deck|only has|fifty two.|If nobody|quits,|you all share|the last card."),
("Say you have four hearts, and one card left to come. Nine hearts are still out there, so you feel lucky.","Say you have|four hearts,|and one card|left to come.|Nine hearts|are still|out there,|so you|feel lucky."),
("But look at the other players. Five of those hearts are lying face up in front of them. They are extinct.","But look at|the other players.|Five of|those hearts|are lying|face up|in front of them.|They are|extinct."),
("Your chance just crashed, from about twenty six in a hundred, down to about twelve.","Your chance|just crashed,|from about|twenty six|in a hundred,|down to|about twelve."),
("The answer was lying on the table the whole time. And only the dinosaur was reading it.","The answer|was lying|on the table|the whole time.|And only|the dinosaur|was|reading it.")]
ph=[dict(say=s,cap=c,pause=0 if i==0 else .5) for i,(s,c) in enumerate(P)]; ph[-1]['pause']=.6
for s,c in P: assert s.split()==c.replace('|',' ').split(),c
_,t,w,T=voice.synth(ph,O+'voice.wav'); json.dump(dict(phrases=ph,times=t,words=w,total=T),open(O+'timing.json','w'),indent=1)
for a,ws in zip(t,w): print(a,' '.join(f'{x}({b:.2f})' for x,b,_ in ws))
print(T)
