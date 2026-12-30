"""Bus Route Planner - Dijkstra routing over a bus stop network."""
import heapq
from collections import defaultdict

class Network:
    def __init__(self): self.edges=defaultdict(list)
    def add(self,a,b,km,mins,route):
        self.edges[a].append((b,km,mins,route)); self.edges[b].append((a,km,mins,route))
    def shortest(self,start,goal):
        pq=[(0,start,[],0)]; seen={}
        while pq:
            t,node,path,km=heapq.heappop(pq)
            if node in seen and seen[node]<=t: continue
            seen[node]=t
            if node==goal: return t,km,path
            for nxt,d,mins,route in self.edges[node]:
                heapq.heappush(pq,(t+mins,nxt,path+[(node,nxt,route)],km+d))
        return None

def fare(km, concession=0):
    slabs=[(5,10),(10,20),(20,35),(40,60),(float("inf"),90)]
    base=next(p for limit,p in slabs if km<=limit)
    return round(base*(1-concession),2)

def wait_time(headway_min): return headway_min/2  # average wait

if __name__=="__main__":
    n=Network()
    for a,b,km,m,r in [("Depot","Market",3,10,"R1"),("Market","Station",4,14,"R1"),
        ("Station","University",6,18,"R2"),("Depot","Hospital",5,16,"R3"),
        ("Hospital","University",4,13,"R3"),("Market","Hospital",2.5,9,"R4"),
        ("University","Airport",12,30,"R2"),("Station","Airport",15,38,"R5")]:
        n.add(a,b,km,m,r)
    for dest in ("University","Airport","Hospital"):
        t,km,path=n.shortest("Depot",dest)
        print(f"Depot -> {dest}: {t} min, {km} km, fare Rs {fare(km)} (student Rs {fare(km,0.5)})")
        for a,b,r in path: print(f"  {r}: {a} -> {b}")
    print("Avg wait, 12-min headway:",wait_time(12),"min")
