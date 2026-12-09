import json
from main import review
# Synthetic labels indicate whether a fictional message warrants manual review.
CASES=[('Emergency drill scheduled',False),('Please call for help',True),('Good morning',False),('Please send assistance now',True),('I need help with homework',False),('Emergency at reception',True)]
def evaluate():
    rows=[{'text':s,'expected':y,'actual':review(s)} for s,y in CASES]
    return {'cases':rows,'matches':sum(r['expected']==r['actual'] for r in rows),'total':len(rows)}
if __name__=='__main__':print(json.dumps(evaluate(),indent=2))
