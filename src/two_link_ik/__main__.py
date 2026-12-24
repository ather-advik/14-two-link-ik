import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Solve planar two-link inverse kinematics for the elbow-up branch.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
