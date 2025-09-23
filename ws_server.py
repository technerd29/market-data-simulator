
import asyncio, json, time, math
import numpy as np
import websockets

SYMS=['CL','NG','HO','RB']

def step(p, vol=0.25):
    return max(1e-6, p + np.random.normal(0, vol))

async def stream(websocket):
    last={s:100+2*i for i,s in enumerate(SYMS)}
    while True:
        for s in SYMS:
            last[s]=round(step(last[s]), 2)
            msg={"type":"tick","symbol":s,"price":last[s],"t":int(time.time()*1000)}
            await websocket.send(json.dumps(msg))
        await asyncio.sleep(0.3)

async def main():
    async with websockets.serve(stream, "0.0.0.0", 8765):
        print("WS server on ws://localhost:8765")
        await asyncio.Future()

if __name__=="__main__":
    asyncio.run(main())
