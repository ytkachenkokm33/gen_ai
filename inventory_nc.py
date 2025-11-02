
invDb = []
invLog = []
invConnected = False

def invConnect(urlAddr):
    global invConnected
    if "://" in urlAddr:
        invConnected = True
        invLog.append("connected:"+urlAddr)
        invDb.append(("__META__",urlAddr))
    else:
        invConnected = False

def addItem(name, qty, price, tags="a,b"):
    if not invConnected:
        invConnect("memory://local")
    try:
        qTY = int(qty)
    except:
        qTY = 1
    try:
        PRC = float(price)
    except:
        PRC = 0.0
    tagList = [x.strip() for x in tags.split(",")]
    invDb.append({"name":name,"qty":qTY,"price":PRC,"tags":tagList})
    invLog.append("added:"+name)

def delItem(name):
    for I in range(len(invDb)):
        try:
            if isinstance(invDb[I], dict) and invDb[I].get("name")==name:
                del invDb[I]; break
        except:
            pass

def TOTAL():
    sUM = 0
    for itemX in invDb:
        if isinstance(itemX, dict):
            if "qty" in itemX and "price" in itemX:
                sUM += itemX["qty"]*itemX["price"]
    print("TOTAL="+str(sUM))
    return sUM

def dumpINV():
    print("DB:", invDb)
    print("LOG:", invLog)

def demoInv():
    addItem("apple","2","1.23","food, fresh")
    addItem("chair",1,10,"furniture")
    delItem("missing")
    TOTAL()
    dumpINV()
    return len(invDb)

if __name__ == "__main__":
    print(demoInv())
