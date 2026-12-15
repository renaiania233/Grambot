import colorama,requests
from colorama import init
init()
import websocket
import json
import ssl
import time,os
import threading
from datetime import datetime, timezone
import pandas as pd
import numpy as np
import math
import matplotlib
import traceback
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import math
from requests import session
import urllib.parse
import copy


from matplotlib.patches import Rectangle
TOKEN_ = os.environ.get("TELEGRAM_BOT_TOKEN")
print(TOKEN_)
CHAT_ID=os.environ.get("TELEGRAM_CHAT_ID")
COOKIE_= os.environ.get("COOKIE")
print(CHAT_ID)
def AUTO_RELUNCH():
    time.sleep(21000)
    while True:
        try:
            dss={"workflow":".github/workflows/run-bot.yml",
                "branch":"main",
                "show_workflow_tip":""
                }
            headers={
                "accept":"*/*",
              #  "accept-encoding":"gzip, deflate, br, zstd",
                "accept-language":"fr-FR,fr;q=0.9,ar-DZ;q=0.8,ar;q=0.7,en-US;q=0.6,en;q=0.5",
                "baggage":"session.id=7704c922-d471-401a-a49d-341cc347c7c5",
                "content-length":"369",
                "cookie":COOKIE_,#"_octo=GH1.1.929647033.1783641681; _device_id=90a830c932a17d311d8cc595ca371818; datadome=DloIDqvQsMLo__CffHftNY2G_hhG6ShTEdq75~h_Imub~o~NrfEjcXiPQOcwobdXQFEKVw6fCb7GIRLDkHAfaeHwAg2jGz~g45C~FVZeXep~vhxzvhicRyfLrmnFCdW8; saved_user_sessions=211106746%3ARlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; user_session=RlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; __Host-user_session_same_site=RlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; logged_in=yes; dotcom_user=renaiania233; ui_eligible=true; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; cpu_bucket=lg; preferred_color_mode=light; tz=Africa%2FLagos; _dd_s_v2=id=b972019f-9841-4ee8-8c08-388b2f4c0289&created=1794181486719&expire=1794183269687&c=0; _gh_sess=KfW4c0JcUt7S3RTA%2FCuZ6r4K%2BRTtXD7Eec84WGcayrOIF6xotV148KSZLnv1MzpTVRgEWrSm%2F9NK8m%2BtqpapQSXC12gxyPHlYWo%2B%2BqT1jyojHJeXGeZWS%2B%2Bq5D56shADRpW4hlBShc6T4phdxQo1jiT%2Fav0lrfqVd0yHZHYZJ52ogwcnzCuMp0Ze7AB6rUkEtpfEuRi8gK9g2chpWusGI3MON0TOSnI4x%2FlACjdAgOOabmD1FQkkhdTpBzHRvBt47RW5%2FVKeaHVdUxhaDy5M2vzIryl9avOeh%2BXKRSPVp%2BeZZ227c6rp%2Fu9vYEcJ74cTnbSd%2Bgvjg5IzIAJuO2PrgpY3qXfV3WJmOMYmTH78gdXiy9%2FXanCpS4h85fCUYBCl--boJkWJR0b3cnzgMe--IkrwUwMZK7vRlWt9vcYWKQ%3D%3D",
                "github-verified-fetch":"true",
                "origin":"https://github.com",
                "priority":"u=1, i",
                "referer":"https://github.com/renaiania233/Grambot/actions/workflows/run-bot.yml",
                "sec-fetch-dest":"empty",
                "sec-fetch-mode":"cors",
                "sec-fetch-site":"same-origin",
                "traceparent":"00-000000000000000086ac5083845e1425-12e51a4c09cbb621-01",
                "tracestate":"dd=s:1;o:rum",
                "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
                "x-fetch-nonce":"v2:39bae150-42db-fd29-0b00-7bebd8132511",
                "x-github-client-version":"bbfbb7e891aed5add378e5888804c668fff1c288",
                "x-requested-with":"XMLHttpRequest"


            }
            cxcx = requests.post("https://github.com/renaiania233/Grambot/actions/manual",headers=headers,data=dss,allow_redirects=False)
            if  cxcx.status_code==200:
                success=True
                REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n SERVER RUNNING : OK\nRENEWED:NOW  \n")
                return
            else:
                REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n 🔴UNEXPECTED ERROR ({})WHILE SYNC, \n🔴Please Update Your Cookie  !  \n".format(cxcx.status_code))
        except Exception as err:
            print(err)
            time.sleep(30)
            continue
zhk = threading.Thread(target=AUTO_RELUNCH)
zhk.start()
cookie_dead_alert=False
cookie_renewed_alert=False
def GITHUB_FILE(update=False,data=None,name=None):
    global cookie_dead_alert , COOKIE_
    if update==True:
        try:
            p=session()
            p.headers={}
            p.headers.update({
                "accept":"text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
             #   "accept-encoding":"gzip, deflate, br, zstd" ,
                "accept-language":"fr-FR,fr;q=0.9,ar-DZ;q=0.8,ar;q=0.7,en-US;q=0.6,en;q=0.5",
                "cache-control":"max-age=0",
                "cookie":COOKIE_,#"_octo=GH1.1.929647033.1783641681; _device_id=90a830c932a17d311d8cc595ca371818; datadome=DloIDqvQsMLo__CffHftNY2G_hhG6ShTEdq75~h_Imub~o~NrfEjcXiPQOcwobdXQFEKVw6fCb7GIRLDkHAfaeHwAg2jGz~g45C~FVZeXep~vhxzvhicRyfLrmnFCdW8; saved_user_sessions=211106746%3ARlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; user_session=RlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; __Host-user_session_same_site=RlWkHD2k076ZhfLBUQYKeTk-DS4wmt7OqoX2KNRj1hqSIypg; logged_in=yes; dotcom_user=renaiania233; ui_eligible=true; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; cpu_bucket=lg; preferred_color_mode=light; tz=Africa%2FLagos; _dd_s_v2=id=b972019f-9841-4ee8-8c08-388b2f4c0289&created=1794181486719&expire=1794183269687&c=0; _gh_sess=KfW4c0JcUt7S3RTA%2FCuZ6r4K%2BRTtXD7Eec84WGcayrOIF6xotV148KSZLnv1MzpTVRgEWrSm%2F9NK8m%2BtqpapQSXC12gxyPHlYWo%2B%2BqT1jyojHJeXGeZWS%2B%2Bq5D56shADRpW4hlBShc6T4phdxQo1jiT%2Fav0lrfqVd0yHZHYZJ52ogwcnzCuMp0Ze7AB6rUkEtpfEuRi8gK9g2chpWusGI3MON0TOSnI4x%2FlACjdAgOOabmD1FQkkhdTpBzHRvBt47RW5%2FVKeaHVdUxhaDy5M2vzIryl9avOeh%2BXKRSPVp%2BeZZ227c6rp%2Fu9vYEcJ74cTnbSd%2Bgvjg5IzIAJuO2PrgpY3qXfV3WJmOMYmTH78gdXiy9%2FXanCpS4h85fCUYBCl--boJkWJR0b3cnzgMe--IkrwUwMZK7vRlWt9vcYWKQ%3D%3D",
                "priority":"u=0, i",
                "sec-fetch-dest":"document",
                "sec-fetch-mode":"navigate",
                "sec-fetch-site":"none",
                "sec-fetch-user":"?1",
                "upgrade-insecure-requests":"1",
                "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36"
            })

            html=p.get("https://github.com/renaiania233/Grambot/edit/main/{}.json".format(name)).text
            st=html.find("currentOid")+12
            end =st+40
            token=html[st:end]
            if str("TYPE html>") in str(token):
                if cookie_dead_alert==False:
                    print("COOKIE DEAD !!!")
                    REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n 🔴ERROR WHILE SYNC, \n🔴Please Update Your Cookie AND RESTART THE SCRIPT !  \n")
                    cookie_dead_alert=True
            else:
           #     if str(os.environ.get("COOKIE")) !=str(COOKIE_):
           #         print("cookie RENEWED !")
           #         REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n 🟢 COOKIE UPDATED SUCCESSFULLY  !  \n")
           #         COOKIE_= os.environ.get("COOKIE")
                cookie_dead_alert=False


         #   print("TOKENNN : {}".format(token))
            p.headers.update({
                
            "accept":"application/json",
            "accept-encoding":"gzip, deflate, br, zstd",
            "accept-language":"fr-FR,fr;q=0.9,ar-DZ;q=0.8,ar;q=0.7,en-US;q=0.6,en;q=0.5",
            "baggage":"session.id=3078d495-75f9-4034-8eca-a541fe7e8c3b",
            "content-length":"1535",
            #"cookie":"_octo=GH1.1.929647033.1783641681; _device_id=90a830c932a17d311d8cc595ca371818; datadome=DloIDqvQsMLo__CffHftNY2G_hhG6ShTEdq75~h_Imub~o~NrfEjcXiPQOcwobdXQFEKVw6fCb7GIRLDkHAfaeHwAg2jGz~g45C~FVZeXep~vhxzvhicRyfLrmnFCdW8; cpu_bucket=lg; preferred_color_mode=light; tz=Africa%2FLagos; saved_user_sessions=211106746%3A1mnBBPD0qWO4O4pZanjvqZDl_he_KkT-_mKM_dBBcQ3sU11I; user_session=1mnBBPD0qWO4O4pZanjvqZDl_he_KkT-_mKM_dBBcQ3sU11I; __Host-user_session_same_site=1mnBBPD0qWO4O4pZanjvqZDl_he_KkT-_mKM_dBBcQ3sU11I; tz=Africa%2FLagos; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; logged_in=yes; dotcom_user=renaiania233; ui_eligible=true; last_write_ms=1792605199185; _gh_sess=8SnWBxKOIhQDsGf2pDE1%2Fkmylx01qNEZLTSRStdcD%2FsIMPHnP0OKohxIf6H9wnExwruX8EC4M5nrfO68uIFI5gyOnrU37%2F21cB3y1xudxKZW4S%2Fgo48OXuwJ5LF1e6D1mbj27W3l%2FnFJk7FFELe%2BlardovXHQJO14Uoha%2F3v1BA0esuJxwvPL%2BpJHAi5qRtUZeAo2Pad%2B1x%2FeVK%2FOcgprhBROuyZtJaVeknOv11RzN5%2FwNxz%2Fha%2FVdFUUst1h%2FK3bslcibaTNo%2FfwsHqCoGGSscWT2iKsM8cn1MiKRYcC3qvB93zwUgag0%2FD6lZhDcmXgWs4ooVswaiQ0NzBQxewO7KDF73lt30BSUIpKLbd%2FXykim%2Bz14Z3CI30tWdM3kJxCOo7pKTnCKVY%2F8BlPOHQl1PQ51ZW8tUDOMvXsGB0z8Y0Gsjy4CfaEtkWRQr7nz%2Bbk7xeJD5GVNPyDvn1O46IdMdUCKG%2BUV4Q%2BhyKX0iDZkAzbtsw6zgbBfYOi0cgygU8Uf8uRjM4Sm66KekwM3OgjVJy19hd6AaXcQTS%2BjIiLadQySiPithdOY1yFGb%2BbTNqfLMOtQVpTXnWkmnHmjdN6zAaRuz3Bg5J4lM56mIZeqq6GOdQovrVmSSAbs45KELzTv5Kzzx3BKF9kkYsAZ55Z8ppB1yvTAn%2FJ1Fgqesduis1Umivo3nNmyrGDsCO3v9i--AS6Wte4hG26SFn4S--bMp9gfvedQ1yw2FE%2BzkfOg%3D%3D; _dd_s_v2=id=3078d495-75f9-4034-8eca-a541fe7e8c3b&created=1792602651755&expire=1792606119769&c=0",
            "github-verified-fetch":"true",
            "origin":"https://github.com",
            "priority":"u=1, i",
            "referer":"https://github.com/renaiania233/Grambot/edit/main/{}.json".format(name),
            "sec-ch-ua-mobile":"?0",
            "sec-fetch-dest":"empty",
            "sec-fetch-mode":"cors",
            "sec-fetch-site":"same-origin",
            "traceparent":"00-0000000000000000e91f28c7f68afa09-591aba609b8fc7d7-01",
            "tracestate":"dd=s:1;o:rum",
            "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
            "x-fetch-nonce":"v2:b13d9779-3075-420c-a01c-00f2ff2303c7",
            "x-github-client-version":"8025b1b93e54dea8480f99977820ff685f4621d3",
            "x-github-ui-service":"true",
            "x-requested-with":"XMLHttpRequest"

            })
            payload={
            "message":"Update {}.json".format(name),
            "placeholder_message":"Update {}.json".format(name),
            "description":"",
            "commit-choice":"direct",
            "target_branch":"main",
            "quick_pull":"",
            "guidance_task":"",
            "commit":token,
            "same_repo":"1",
            "pr":"",
            "content_changed":"true",
            "filename":"{}.json".format(name),
            "new_filename":"{}.json".format(name),
            "value":data
            }
        
            test= p.post("https://github.com/renaiania233/Grambot/tree-save/main/{}.json".format(name),data=payload).json()["data"]["commitQuorumPollPath"]
           # print(test)
            return(True)
        except Exception as e:
            REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n ERROR UPDATING_FILE: {}.json \n{}".format(name,str(e)))
    elif update==False:
        datoss = requests.get("https://raw.githubusercontent.com/renaiania233/Grambot/refs/heads/main/{}.json".format(name)).json()
        return(datoss)


db_manager=[]
db_trades={}
pause=False
RISK_MANAGEMENT_MODES={"V1":"PARTIAL 50% AT 1R + MOVE SL TO BE THEN LET RUNNER TO BE OR TP2.","V2":"PARTIAL 50% AT 1R THEN LET RUNNER TO SL(BE) OR TP2."}
RISK_MANAGMENT_VERSION= "V2"
liss={"1":7050*2,"5":35250*2 ,"15": 450000,"30":211500*2,"60":423000*2,"240":1695609*2 ,"D":10152000*2,"W":71064000*2,"M":284256000*2}

dbass={"1":"1 m","5":"5 m","15":"15 m","30":"30 m","60":"1 H","240":"4 H","D" :"1 D","W":"1 W","M":"1 M"}

higher_time_frames = {"1":"5:5","5":"15:3","15":"30:2","30":"60:2","60":"240:4"}

# Your request
os.system("cls")
os.system("clear")
#db_manager={}
ALREADY_ALERTED_TRADES=[]
indexed_db={"last_message":None}


##############################################################
PRICE_ALERTS_DB=[]
REMAINDER={"time":None,"Notice":""}
def REMAINDER_BY_TIMING():
    detect_kill=REMAINDER["time"]
    while True:
        if REMAINDER["time"]==None:return
        else: 
            tm_=REMAINDER["time"]
            time.sleep(float(tm_)*60)
            if detect_kill != REMAINDER["time"]:return
            if REMAINDER["time"]==None:return
            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=🕒 ➖ Market Watch Reminder ➖ 🕒 \n{}".format(REMAINDER["Notice"]))
            message_id=str(ssd.json()["result"]["message_id"])
            time.sleep(5)
            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/deleteMessage?chat_id="+CHAT_ID+"&message_id={}".format(message_id))
            if ssd.json()["ok"]==True:
                continue
            else:print(ssd.text)



def PRICE_ALERT(paire,price,max_alerts=3,interval=60,data__=None,already_alrtd=0,reached=False,updated_sync=False):
    already_alrtd=already_alrtd
    reached=reached
    updated_sync=updated_sync
    ws = websocket.create_connection(
        "wss://node1-app.litemarkets.com/cabinet/socket.io/?EIO=4&transport=websocket",
        header={
            "Host": "node1-app.litemarkets.com",
            "Connection": "Upgrade",
            "Pragma": "no-cache",
            "Cache-Control": "no-cache",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:141.0) Gecko/20100101 Firefox/141.0",
            "Upgrade": "websocket",
            "Origin": "https://my.litefinance.org",
            "Sec-WebSocket-Version": "13",
           # "Accept-Encoding": "gzip, deflate, br, zstd",
            "Accept-Language": "en-US,en;q=0.9,fr-FR;q=0.8,fr;q=0.7",
            "Sec-WebSocket-Key": "Wqs6lkAHpGgcsdErRFOihQ==",
            "Sec-WebSocket-Extensions": "permessage-deflate; client_max_window_bits"
        },
        sslopt={"cert_reqs": ssl.CERT_NONE},
        timeout=None
    )
    #ws.settimeout(10)

    try:
        # Engine.IO handshake
        #print(ws.recv())

        ws.send("40")


        while True:
            msg = ws.recv()

            if msg == "2":
                ws.send("3")
                continue

            if msg.startswith("40"):
                break

        ws.send(
            '42["chart_subscribe",{"server":18,"symbol":"%s"}]'%(paire)
        )

        #print("Subscribed to {}".format(paire))

        while True:
            #print("hoho")
            while pause ==True:
                time.sleep(5)
              #  print("PRICE ALERT CURRENTLY PAUSED !")
                continue
            time.sleep(5)
            if data__ not in PRICE_ALERTS_DB  and  reached==False:
                return 
            try:
                response = ws.recv()
                #print(response)
            except Exception as e :
             #   print("nn")
                print(e)
                ws.close()
                PRICE_ALERT(paire,price,max_alerts=max_alerts,interval=interval,data__=data__,already_alrtd=already_alrtd,reached=reached,updated_sync=updated_sync)
                return
                #print("INVALID PAIRE REQUESTED !")
                
               # return None

            if response == "2":
                try:
                    ws.send("3")
                except Exception as e: 
                    #print("xx")
                    print(e)
                    ws.close()
                    PRICE_ALERT(paire,price,max_alerts=max_alerts,interval=interval,data__=data__,already_alrtd=already_alrtd,reached=reached,updated_sync=updated_sync)
                    return


            if not response.startswith("42"):

                continue

            try:
                event, data = json.loads(response[2:])

                # Only accept EURUSD price events
                if event == "c" and data[1] == paire:

                    price_data = {
                        "symbol": data[1],
                        "bid": data[2],
                        "ask": data[3],
                        "timestamp": data[4],
                        "spread": data[5],
                        "extra": data[6]
                    }
                    
                   # print(price_data)
                    if price>=data__["CURRENT-PRICE"] :
                        if data[2]>=price or reached==True:
                                reached=True
                                already_alrtd+=1
                                ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🔔➖➖➖PRICE-ALERT➖➖➖🔔\n\n➖ {} >= {} REACHED ❗\n➖CURRENT-PRICE: {}\n➖NOTICE: {}\n\n➖➖➖ALERT({}/{})➖➖➖".format(paire,price,data[2],data__["Notice"],already_alrtd,max_alerts))
                                #print(ssd.text)
                                time.sleep(interval)
                                if updated_sync==False:
                                    updated_sync=True
                                    if data__ in PRICE_ALERTS_DB:
                                        PRICE_ALERTS_DB.remove(data__)
                                        updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                                        #print("updated here")
                    if price<=data__["CURRENT-PRICE"] :
                        if data[2]<=price or reached==True:
                                reached=True
                                already_alrtd+=1
                                ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🔔➖➖➖PRICE-ALERT➖➖➖🔔\n\n➖ {} <= {} REACHED ❗\n➖CURRENT-PRICE: {}\n➖NOTICE: {}\n\n➖➖➖ALERT({}/{})➖➖➖".format(paire,price,data[2],data__["Notice"],already_alrtd,max_alerts))
                                #print(ssd.text)
                                time.sleep(interval)
                                if updated_sync==False:
                                    updated_sync=True
                                    if data__ in PRICE_ALERTS_DB:
                                        PRICE_ALERTS_DB.remove(data__)
                                        updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                                        #print("updated here")
                    if already_alrtd>=max_alerts:
                        if data__ in PRICE_ALERTS_DB:
                            PRICE_ALERTS_DB.remove(data__)
                            updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                        #    print("updated here at end ")
                        return True


                    #print(price_data)

            except Exception as e :#(json.JSONDecodeError, IndexError, TypeError):
                print(e)
                continue

    except Exception as e :#KeyboardInterrupt:
        print(e)
        print("RELUNCHING FUNCTION FROM 0")
        ws.close()
        PRICE_ALERT(paire,price,max_alerts=max_alerts,interval=interval,data__=data__,already_alrtd=already_alrtd,reached=reached,updated_sync=updated_sync)
        return

#    finally:
 #       ws.close()


#####################################################################################################################################


def REQUEST_(url,headers=None,payload=None,json=None):
    for i in range(0,50):
        try:
           # print(json)
            req = requests.get(url+'&link_preview_options={"is_disabled":true}',timeout=30,headers=headers,json=json)
          #  print(req)
            if "Too Many Requests" in req.text:print("Too Many Requests");time.sleep(3);continue
            return req
        except Exception as e :
            print(e)
            time.sleep(5)
            continue


def BLOCK_MESSAGES():
    payl= {'chat_id': -1004324675339, 'permissions': {'can_send_messages': False, 'can_send_audios': False, 'can_send_documents': False, 'can_send_photos': False, 'can_send_videos': False, 'can_send_video_notes': False, 'can_send_voice_notes': False, 'can_send_polls': False, 'can_send_other_messages': False, 'can_add_web_page_previews': False}}
    a = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/setChatPermissions",json=payl)
    #if a.text=='{"ok":true,"result":true}':
    return
def UNBLOCK_MESSAGES():
    payl= {'chat_id': -1004324675339, 'permissions': {'can_send_messages': True, 'can_send_audios': True, 'can_send_documents': True, 'can_send_photos': True, 'can_send_videos': True, 'can_send_video_notes': True, 'can_send_voice_notes': True, 'can_send_polls': True, 'can_send_other_messages': True, 'can_add_web_page_previews': True}}
    a = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/setChatPermissions",json=payl)
    #if a.text=='{"ok":true,"result":true}':
    return

UNBLOCK_MESSAGES()
old_db_manager=[]
def MAIN_TELEGRAM_RESPONDER():
    global pause ,old_db_manager

   # global pause
    while True:
        try:
            if old_db_manager!=db_manager:
                with open("db.json","w") as w :
                    w.write(json.dumps(db_manager))
                ####################################
                updx= GITHUB_FILE(update=True,data=json.dumps(db_manager),name="db")
                old_db_manager=copy.deepcopy(db_manager)
#####################################
            print("currently there is no recent message on the group !")
            ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/getUpdates?offset=-1").json()
            #print(ssd)
            #print("--------------------------------------------")
            if "callback_query" not in str(ssd):
                try:
                    checkpoint = (ssd["result"][-1]["update_id"])#[-1]["message"]["date"])

                except:
                    #print("currently there is no recent message on thrr group ")
                    time.sleep(10)
                    continue
            else:
                #####################################
                    try:
                        checkpoint = ssd["result"][-1]["update_id"]#[-1]["callback_query"]["message"]["date"]
                    except:
                       # print("currently there is no recent message on thrr group ")
                        time.sleep(10)
                        continue
                    ####################################
            #print(str(checkpoint) +"  "+ssd["result"][-1]["message"]["text"])
            #print(indexed_db["last_message"])
            if indexed_db["last_message"]==None:indexed_db["last_message"]=checkpoint; time.sleep(10);continue
            elif indexed_db["last_message"]!=checkpoint:
                indexed_db["last_message"]=checkpoint
                #BLOCK_MESSAGES()
                if "callback_query" not in str(ssd):
                    try:
                        msg=ssd["result"][-1]["message"]["text"]
                        print(msg)
                    except :
                        msg=""
                else:
                    ############################
                        try:
                            answer_button= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/answerCallbackQuery?callback_query_id="+str(ssd["result"][-1]["callback_query"]["id"]))
                            print(answer_button.json())
                            msg=ssd["result"][-1]["callback_query"]["data"]
                            print(msg)
                        except:
                            msg=""
                        ###########################
                print(msg)
                if "/is_bot_online" in msg:
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n BOT-STATUS : RUNNING ONLIGNE ✅")
                    time.sleep(2)
                #    UNBLOCK_MESSAGES()
                elif "/take_picture_from" in msg :
               #     BLOCK_MESSAGES()
                    try:
                        paire = msg.split()[1]
                        timeframe= str(msg.split()[2])
                        
                        j = dbass[timeframe]
                        sti=liss[timeframe]
                        starter = GET_CNDLSTICKS_CHART(timeframe,j,int(time.time())-sti,int(time.time())+ 3600*8,paire,PARAM=None)
                        sti = threading.Thread(target=starter.CHECK_FVG_AVAILABILITY,args=(db_manager,0,True))
                        sti.start()
                    except KeyError :
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n❌ INVALID TIME FRAME ,PLEASE USE THIS FORMAT <PAIRE> <TIMEFRAME(min)> \n-AUTHORIZED TIMEFRAMES : [1,3,5,15,30,60,240,D,W,M] .")
                    except Exception as e :
                        print(e)
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🚫   CHECK THIS COMMAND FORMAT:  COMMAND <PAIRE> <TIMEFRAME> \n {}  ".format(e))
              #      UNBLOCK_MESSAGES()
                    
                elif "/start_new_tracker_on" in msg :
                 #   BLOCK_MESSAGES()
                    if len(msg.split()) < 10 :
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖NO ENOUGH PARAMETERS ❌\n➖CHECK THIS FORM:  COMMAND <PAIRE> <TIMEFRAME(BASE)-PICTURE> <NBR-CANDLES> <MIN-SL-DISTANCE> <MAX-SL-DISTANCE> <HIGHER-TF-PICTURE> <ADX-LTF-PERIODE> <ADX-VAR-CHK> <REFRESH(sec)>\n  ")
                        #UNBLOCK_MESSAGES()
                        #continue
                    else:
                        paire = msg.split()[1]
                        timeframe= str(msg.split()[2])
                        param = int(msg.split()[3])
                        min_stop_distance= float(msg.split()[4])
                        max_stop_distance= float(msg.split()[5])
                        #ltf_periode=int(msg.split()[6])
                        higher_tf=str(msg.split()[6])
                        try:
                            j = dbass[higher_tf]
                            sti=liss[higher_tf]
                        except Exception as e :
                            print(e)
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ ERROR PARAMETER HIGHER TIME FRAME TO CAPTURE 🚫\n  ")
                            continue
                        adx_ltf= int(msg.split()[7])#adx peridoe
                        if adx_ltf == 0:
                            adx_chk= 0
                        else:
                            adx_chk= float(msg.split()[8])
                        
                        timing_ = int(msg.split()[9])
                        j = dbass[timeframe]
                        sti=liss[timeframe]
                        di = {"PAIRE":paire,"RUNNING":True,"TF-NAME":j,"TIMEFRAME":timeframe,"TIMING":timing_,"SETTINGS":param,"MIN-SL":min_stop_distance,"MAX-SL":max_stop_distance,"HIGHER-TF":higher_tf,"ADX-LTF-PERIODE":adx_ltf,"ADX-LTF-CHK":adx_chk}
                        print(di)
                        print(db_manager)
                        print(type(di))
                        print(type(db_manager))
                        if di not in db_manager:
                            
                            starter = GET_CNDLSTICKS_CHART(timeframe,j,int(time.time())-sti,int(time.time())+8*3600,paire,param,min_stop_distance,max_stop_distance,higher_tf,adx_ltf ,adx_chk)
                            sti = threading.Thread(target=starter.CHECK_FVG_AVAILABILITY,args=(di,timing_,False,False,True))
                            sti.start()

                                #starter.CHECK_FVG_AVAILABILITY()
                        else:
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖REQUESTED RUNNER WAS ALREADY RUNING ON THE DB ! 🚫 \n  ")
                  #  UNBLOCK_MESSAGES()
                elif "/show_active_trackers" in msg :
                    print("show trackers")
                    msg = ""#json.dumps(db_manager)#.replace('}, "','}, \n\n"')
                    for index , runner in enumerate(db_manager):
                        msg+="➖{})  {} \n\n".format(index,runner)

                    if msg=="":msg="\n\nNO ACTIVE TRACKER !, DB EMPTY"
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n 🆗 THIS IS THE CURRENT DB-STATUS: \n{}  ".format(str(msg)))
                 #   print(ssd.text)
                    #UNBLOCK_MESSAGES()
                elif "/kill_tracker" in msg : 

                   # BLOCK_MESSAGES()
                    keyboard = {
                                "inline_keyboard": [
                                    [
                                        {
                                            "text": "🟢SHOW-ACTIVE-TRACKERS🟢",
                                            "callback_data": "/show_active_trackers"
                                        }
                                    ]
                                ]
                            }
                    if len(msg.split()) < 2 :
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ NO ENOUGH PARAMETERS ❌\n,CHECK THIS FORM:  COMMAND <INDEX> \n  ")
                        message_id=str(ssd.json()["result"]["message_id"])
                        ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))
                    else:
                        index = int(msg.split()[-1])
                        try:
                                targetted= db_manager[index]
                            #if targetted["RUNNING"]==True:
                                del db_manager[index]
                                ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ {} KILLED FROM DB-TRACKERS 🚫\n  ".format(str(targetted)))
                                message_id=str(ssd.json()["result"]["message_id"])
                                ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))
                                
                        except IndexError :
                            
                            
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ ({}) NOT VALID INDEX IN DB-TRACKERS ❌".format(str(index)))
                            message_id=str(ssd.json()["result"]["message_id"])
                            ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))
                    #UNBLOCK_MESSAGES()
                        

                elif "/show_result_for_trade_id" in msg :
                    try:
                        
                        trade_id=str(msg.split()[1])
                        print(trade_id)
                        if trade_id in list(db_trades.keys()) :
                            j = dbass[str(db_trades[trade_id]["TIME-FRAME"])]
                            print(j)
                            sti=liss[str(db_trades[trade_id]["TIME-FRAME"])]
                            print(sti)
                            paire=str(db_trades[trade_id]["PAIRE"])
                            print(paire)
                        
                            starter = GET_CNDLSTICKS_CHART(db_trades[trade_id]["TIME-FRAME"],j,str(trade_id),str(int(trade_id)+sti),paire,0)
                            sti = threading.Thread(target=starter.CHECK_FVG_AVAILABILITY,args=(db_manager,0,False,True))
                            sti.start()
                        else:
                            print(db_trades)
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n  ❌ {} NOT ALREADY REGISTERED AS TRADE ON THE DB !  \n  FAILED TO CHECK TRADE RESULT FOR THIS TRADE-ID".format(str(trade_id)))



                    except Exception as e :
                        print("erroiii"+str(e))
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ INVALID COMMAND/ARGUMENTS ❌\n COMMAND <TRADE-ID>  ")
                elif "/pause_server" in msg :
                    for listener_ in db_manager:
                        listener_["RUNNING"]=False
                    for alert in PRICE_ALERTS_DB:
                        alert["ACTIVE"]=False
                    updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                    pause=True

                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ ALL CURRENT ACTIVE SERVICES CURRENTLY SUSPENDED ! ⏸")
                elif "/resume_server" in msg:
                    for listener_ in db_manager:
                        listener_["RUNNING"]=True
                    for alert in PRICE_ALERTS_DB:
                        alert["ACTIVE"]=True
                    updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                    pause=False
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ ALL CURRENT ACTIVE SERVICES ARE CURRENTLY RELUNCHED SUCCESSFULLY ! ✅")
                elif "/set_remainder" in  msg:
                    try:
                        _timing=str(msg.split()[1])
                        _notice=""
                        for word in msg.split() [2:]:
                            _notice+=word 
                            _notice+=" "

                        try:
                            float(_timing)
                        except ValueError :
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ INVALID TIMING FOR THE REMAINDER! ❌\n➖Expected numbers but recived text ! ❌")
                            continue
                        if REMAINDER=={"time":None}:
                            uri_=("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n✅ REMAINDER ACTIVATED SUCCESSFULLY \n🕒 WILL BE ALERTED EACH ({}) Min .\n➖NOTICE : {}.".format(_timing,_notice))
                        elif int(_timing)<1:
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n❌ MINIMUM REQUIRED TIMER FOR REMAINDER IS (1 Min) !")
                            continue
                        else:
                            uri_= ("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n✅ REMAINDER UPDATED SUCCESSFULLY \n🕒 WILL BE ALERTED EACH ({}) Min .\n➖NOTICE : {}.".format(_timing,_notice))
                        _prev_=REMAINDER["time"]
                        REMAINDER["time"]=_timing
                        REMAINDER["Notice"]=_notice
                        ssd=REQUEST_(uri_)
                        updx= GITHUB_FILE(update=True,data=json.dumps(REMAINDER),name="REMAINDER")
                        if _prev_ !=_timing:
                            odd=threading.Thread(target=REMAINDER_BY_TIMING)
                            odd.start()
                            
                            
                    except Exception as er:
                        if REMAINDER=={"time":None}:
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🕒 NO REMAINDER ALREADY SET ! .")
                        else:
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🕒 ACTIVE REMAINDER TIMING : {} Min.".format(REMAINDER["time"]))

                elif "/stop_remainder" in msg:

                    if REMAINDER["time"]==None:
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🕒 NO REMAINDER ALREADY SET ! .")
                    else:
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🕒 REMAINDER TIMER ({} Min)\n❗ Notice: {}\n🚫 REMAINDER KILLED OFF !".format(REMAINDER["time"],REMAINDER["Notice"]))
                        REMAINDER["time"]=None
                        REMAINDER["Notice"]=""
                        updx= GITHUB_FILE(update=True,data=json.dumps(REMAINDER),name="REMAINDER")
                elif "/set_price_alert" in msg:
                    if len(msg.split())>3 :
                        paire=msg.split()[1]
                        print(paire)
                        print(msg.split())
                        price=float(msg.split()[2])
                        if len(msg.split())>=5:
                            try:
                                max_alerts=int(msg.split()[3])
                                interval=int(msg.split()[4])
                                _notice_=""
                                for word in msg.split()[5:]:
                                        _notice_+=word
                                        _notice_+= " "
                            except:
                                max_alerts=3
                                interval=60
                                _notice_=""
                                for word in msg.split()[3:]:
                                        _notice_+=word
                                        _notice_+= " "
                    elif len(msg.split())==3:
                            max_alerts=3
                            interval=60
                            _notice_=""

                    else:
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖NO ENOUGH ARGUMENTS ! ❌\n➖COMMAND <PAIRE> <PRICE> <MAX-ALERTS(3)!> <INTERVAL(60)!> <NOTICE(Null)!>")
                        continue
                    
                    ###################
                    strt=GET_CNDLSTICKS_CHART("60","60 m",int(time.time()),int(time.time())+8*3600,paire,0,0,0,0,0 ,0)
                    availability= strt.PREPARE_REQUEST()
                    print (availability)

                    if availability==True:
                        current_price_= float(strt.db[-1]["close"])
                        ppld={"PAIRE":paire,"PRICE":price,"ACTIVE":True,"CURRENT-PRICE":float(current_price_),"MAX-ALERTS":max_alerts,"INTERVAL":interval,"Notice":_notice_}
                        if ppld not in PRICE_ALERTS_DB:
                            PRICE_ALERTS_DB.append(ppld)
                            updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n✅ALERT ADDED INTO WAITLIST:\n➖PAIRE: {}\n➖PRICE: {}\n➖MAX-ALERTS: {}\n➖INTERVAL :{}\n➖SET-WHEN-PRICE: {}\n➖NOTICE: {}\n➖➖➖➖➖➖".format(paire,price,max_alerts,interval,current_price_,_notice_))
                            print(current_price_)
                        else:
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🚫  REQUESTED ALERT WAS ALREADY LUCNHED ON THE DB ! \n  ")
                    else:
                    ###################
                    #current_price_=PRICE_ALERT(paire,price,max_alerts,interval,data__=None,ping=True)
                    #if current_price_==None:
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ {} INVALID PAIRE ! ❌\nUNABLE TO SET PRICE ALERT FOR THIS PAIRE!".format(paire))
                        continue
                    
                    luncher=threading.Thread(target=PRICE_ALERT,args=(paire,price,max_alerts,interval,ppld))
                    luncher .start()
                elif "/remove_price_alert" in msg:
                    keyboard = {
                                "inline_keyboard": [
                                    [
                                        {
                                            "text": "🔔SHOW-WAITLIST-ALERTS🔔",
                                            "callback_data": "/show_waitlist_price_alerts"
                                        }
                                    ]
                                ]
                            }
                    if len(msg.split()) < 2 :
                        ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n🚫  NO ENOUGH PARAMETERS ,CHECK THIS FORM:  <COMMAND> <INDEX> \n  ")
                        message_id=str(ssd.json()["result"]["message_id"])
                        ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))

                    else:
                        index = int(msg.split()[-1])
                        try:
                                targetted= PRICE_ALERTS_DB[index]
                            #if targetted["RUNNING"]==True:
                                del PRICE_ALERTS_DB[index]
                                updx= GITHUB_FILE(update=True,data=json.dumps(PRICE_ALERTS_DB),name="DB_WAITLIST_ALERTS")
                                ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ {} \nREMOVED FROM WAITLIST ALERTS 🚫 \n  ".format(str(targetted)))
                                message_id=str(ssd.json()["result"]["message_id"])
                                ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))
                                                        ##############
                        
                        ##############
                        except IndexError :
                            

               #             text = (
               #                 "[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS)\n"
               #                 "❌ ({}) NOT IN WAITLIST ALERTS\n"
               #                 "Run /show\\_waitlist\\_price\\_alerts to show WAITLIST INDEXES"
               #             ).format(index)

                #            params = {
                #                "chat_id": CHAT_ID,
                #                "parse_mode": "Markdown",
                #                "text": text,
                #                "reply_markup": json.dumps(keyboard)
                #            }

                 #           url = (
                 #               "https://api.telegram.org/bot"
                 #               + TOKEN_
                 #               + "/sendMessage?"
                 #               + urllib.parse.urlencode(params)
                 #           )

                 #           ssd = REQUEST_(url)
                            
                            ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖  ({}) NOT IN WAITLIST ALERTS ❌\n-CLICK HERE TO SHOW LIST-ALERTS-DB\n  ".format(str(index)))
                            message_id=str(ssd.json()["result"]["message_id"])
                            ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))

                            #keyboard = {
                            #    "inline_keyboard": [
                            #        [
                            #            {
                            #                "text": "SET-PRICE-ALERT {} {} ".format("ETHUSD","3535.6"),
                            #                "callback_data": "set_price_alert {} {} {} {}".format("ETHUSD","2345.5",3,60)
                            #            }
                            #        ]
                            #    ]
                            #}
                            #ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&reply_markup="+json.dumps(keyboard)+"&text=➖➖➖➖➖➖➖➖➖")
                elif "/show_waitlist_price_alerts" in msg :
                    msg = ""#json.dumps(db_manager)#.replace('}, "','}, \n\n"')
                    for index , runner in enumerate(PRICE_ALERTS_DB):
                        msg+="➖{})  {} \n\n".format(index,runner)

                    if msg=="":msg="\n\n➖NO PRICE ALERT WATING IN THE DB, EMPTY DB !"
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n 🆗 THIS IS THE CURRENT WAIT-LIST FOR PRICES ALERTS : \n{}  ".format(str(msg)))

                else:
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖ {} : WAS AN INVALID COMMAND ❌".format(msg))
                indexed_db["last_message"]=checkpoint
                #UNBLOCK_MESSAGES()
        except ZeroDivisionError :
            REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n ❌CURRENTLY UNABLE TO CALCULATE STATS ! \nPlease wait/try again after some time!")
        except Exception as e :
            error = traceback.format_exc()
            print("err "+str(error))
            REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n➖{} : WAS AN INVALID COMMAND/ARGUMENT ❌".format(str(e)))
        print("sleeping for 10sec....")
        time.sleep(10)
class GET_CNDLSTICKS_CHART():
    def __init__(self,TIME_FRAME,TF_TO_STR,START,END,SYMBOL,PARAM=3,min_sl=0,max_sl=0,higher_tf=60,adx_periode=9,adx_var_check=22,):
        self.tf=TIME_FRAME
        self.tfcc =TF_TO_STR 
        print(self.tfcc)
        print(self.tf)
        self.start=START
        self.end=END
        self.symbol=SYMBOL
        self.db = []
        self.param=PARAM
        self.result_byID=False
        self.min_sl=min_sl
        self.max_sl=max_sl
        self.higher_tf=higher_tf
        self.adx_periode=adx_periode
        self.adx_var_check=adx_var_check
    def detect_all_runs(self,candles, min_run=3, mode="body"):
        """
        candles : list of CLOSED candle dicts, oldest -> newest
        Scans the WHOLE list and returns a list of dicts, one for every run of
        >= min_run same-color candles that was ended by an opposite candle.
        A run still going at the end of the list is not returned.
        All indexes refer to positions in `candles`.
        """
        def color(c):
            o, cl = float(c["open"]), float(c["close"])
            return 1 if cl > o else -1 if cl < o else 0
     
        colors = [color(c) for c in candles]
        n = len(candles)
        runs = []
     
        i = 0
        while i < n:
            col = colors[i]
            if col == 0:                         # doji, skip
                i += 1
                continue
     
            j = i
            while j + 1 < n and colors[j + 1] == col:
                j += 1                           # run is candles[i..j]
     
            finished = j + 1 < n and colors[j + 1] == -col
            if j - i + 1 >= min_run and finished:
                run = candles[i:j + 1]
                if mode == "body":
                    a, b = float(run[0]["open"]), float(run[-1]["close"])
                    top, bottom = max(a, b), min(a, b)
                else:
                    top = max(float(c["high"]) for c in run)
                    bottom = min(float(c["low"]) for c in run)
     
                runs.append({
                    "direction": "bullish" if col == 1 else "bearish",
                    "length": j - i + 1,
                    "top": top,
                    "bottom": bottom,
                    "mid": (top + bottom) / 2,
                    "start_idx": i,
                    "end_idx": j,
                    "finish_idx": j + 1,
                    "start_ctm": candles[i]["time"],
                    "end_ctm": candles[j]["time"],
                    "finish_ctm": candles[j + 1]["time"],
                })
            i = j + 1
     
        return runs
     

    def detect_finished_run(self,candles, min_run=3, mode="body"):
        """
        candles : list of CLOSED candle dicts, oldest -> newest (open, high, low, close, ctm)
        Returns a dict when the newest candle is an OPPOSITE candle that just ended
        a run of >= min_run same-color candles, otherwise None.
        """
        if len(candles) < min_run + 1:
            return None
     
        def color(c):
            o, cl = float(c["open"]), float(c["close"])
            return 1 if cl > o else -1 if cl < o else 0
     
        last_color = color(candles[-1])
        run_color = color(candles[-2])
        if last_color == 0 or run_color == 0 or last_color == run_color:
            return None
     
        count = 0
        i = len(candles) - 2
        while i >= 0 and color(candles[i]) == run_color:
            count += 1
            i -= 1
        if count < min_run:
            return None
     
        run = candles[len(candles) - 1 - count: len(candles) - 1]
        if mode == "body":
            a, b = float(run[0]["open"]), float(run[-1]["close"])
            top, bottom = max(a, b), min(a, b)
        else:
            top = max(float(c["high"]) for c in run)
            bottom = min(float(c["low"]) for c in run)
     
        return {
            "direction": "bullish" if run_color == 1 else "bearish",
            "length": count,
            "top": top,
            "bottom": bottom,
            "mid": (top + bottom) / 2,
            "start_ctm": run[0]["time"],       # first candle of the series
            "end_ctm": run[-1]["time"], 
            "index":self.db.index(run[-1]),       # last candle of the series
            "finish_ctm": candles[-1]["time"], # the opposite candle that ended it
        }
     
    def PREPARE_REQUEST(self):
        try:
            payload = {
                "period": self.tf,
                "from": self.start,
                "to": self.end,
                "cmd": "history",
                "symbol": self.symbol
                    }
            headers= {
    "accept":"text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    #"accept-encoding":"gzip, deflate, br, zstd",
    "sec-ch-ua":'"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    "sec-ch-ua-mobile":"?0",
    "sec-ch-ua-platform":'"Windows"',
    "accept-language":"en-US,en;q=0.9",
    #"cache-control":"max-age=0",
    #"cookie":"__cf_bm=V08hjYevqvjCfYIuCib4ScQsU3AsYIpLToYAUgfs6oU-1783044267.9888048-1.0.1.1-gH2DTRW5t4gJa0CAi1.J4_t_xbAVa2IYNdfh94dxy8bFA28HFB1RH7g2YRo8eZI9yUZYuOmGZHMCYBlOHtBcZsMtadIgHWY.es0rCVVOYemxLy8y.OQ8kqKbxqbSEfc3.UQJrPBD8QgLwr1yDnwxQQ",
    "priority":"u=0, i",
    "sec-fetch-dest":"document",
    "sec-fetch-mode":"navigate",
    "sec-fetch-site":"none",
    "sec-fetch-user":"?1",
    "upgrade-insecure-requests":"1",
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
            }
            proxies = proxies = {
        "http": "http://127.0.0.1:8080",
        "https": "http://127.0.0.1:8080",
    }       
            
            self.response= REQUEST_("https://my.litefinance.org/chart/get-history?symbol={}&resolution={}&from={}&to={}".format(self.symbol,self.tf,self.start,self.end),headers=headers).json()#,proxies=proxies,verify=False)
            #print(self.response)
            try:
                self.response["data"]
            except KeyError:
                if str("empty") in str(self.response) or "EMPTY" in str(self.response):
                    time.sleep(10)
                    self.PREPARE_REQUEST()
                    return
                ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n {}  ".format(str(self.response).replace("_"," " ,999)))
                return False
            except Exception as err:
                print(err)
                return None
        
            for i in range(0,len(self.response["data"]["t"])):
                    self.db.append({"time":self.response["data"]["t"][i],"open":self.response["data"]["o"][i],"close":self.response["data"]["c"][i],"high":self.response["data"]["h"][i],"low":self.response["data"]["l"][i]})
            print(len(self.db))
            print("START TIME : ",str(self.start))
            print("END TIME : ",str(self.end))
            print(self.tf)
            print("##################")
            return True
        except Exception as e :
            print(e)
            print("ERROR WHILE REQUESTING THE SERVER")
            self.PREPARE_REQUEST()
            return

    def CALCULATE_RSI(self,prices,period=10):
        prices = np.array(prices)
        momentum = np.full_like(prices, np.nan, dtype=float)
        
        for i in range(period, len(prices)):
            momentum[i] = prices[i] - prices[i - period]
        
        return momentum
    def calculate_sma(self, length=15):
        highs=[]
        lows=[]
        for candle in self.db:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
        hl2 = [(h + l) / 2.0 for h, l in zip(highs, lows)]

        sma = []
        for i in range(len(hl2)):
            if i < length - 1:
                sma.append(None)
            else:
                window = hl2[i - length + 1 : i + 1]
                sma.append(sum(window) / float(length))
        self.sma_values = sma 
#        return sma
    def calculate_sma2(self, length=5):
        highs=[]
        lows=[]
        for candle in self.db:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
        hl2 = [(h + l) / 2.0 for h, l in zip(highs, lows)]

        sma = []
        for i in range(len(hl2)):
            if i < length - 1:
                sma.append(None)
            else:
                window = hl2[i - length + 1 : i + 1]
                sma.append(sum(window) / float(length))
        self.sma_values2 = sma
    def calculate_hma_base4 (self,periode=5):
        highs=[]
        lows=[]
        for candle in self.db:
            highs.append(float(candle["low"]))
            lows.append(float(candle["low"]))
        self.hma_values4 = self.calculate_hma(highs, lows, length=5)
    def calculate_hma_base3 (self,periode=15):
        highs=[]
        lows=[]
        for candle in self.db:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
        self.hma_values3 = self.calculate_hma(highs, lows, length=15)
    def calculate_hma_base2 (self,source,periode=20):
        highs=[]
        lows=[]
        for candle in source:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
        self.hma_values2 = self.calculate_hma(highs, lows, length=periode)
        return self.hma_values2
#25 28 5 min  52%win rate dd8 mp12 $26501365 trades
    def calculate_hma_base (self,periode=7):
        highs=[]
        lows=[]
        #print("PERIODE : ".format(periode))
        #print(self.db)
        for candle in self.db:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
        self.hma_values = self.calculate_hma(highs, lows, length=periode)

 
    def calculate_wma(self,data, length):
        """Calculates Weighted Moving Average using pure Python lists."""
        result = []
        weight_denom = (length * (length + 1)) / 2.0

        for i in range(len(data)):
            if i < length - 1:
                result.append(None)
            else:
                window = data[i - length + 1 : i + 1]
                if None in window:
                    result.append(None)
                else:
                    weighted_sum = sum(
                        (j + 1) * val for j, val in enumerate(window)
                    )
                    result.append(weighted_sum / weight_denom)

        return result


    def calculate_hma(self,highs, lows, length=5):
        """Calculates Hull Moving Average (HMA) on (High + Low) / 2 source without external libraries."""
        # 1. Compute hl2 source: (High + Low) / 2
        hl2 = [(h + l) / 2.0 for h, l in zip(highs, lows)]

        half_length = int(length / 2)
        sqrt_length = int(math.sqrt(length))

        # 2. Calculate WMAs for half length and full length
        wma_half = self.calculate_wma(hl2, half_length)
        wma_full = self.calculate_wma(hl2, length)

        # 3. Calculate Raw HMA: (2 * WMA_half) - WMA_full
        raw_hma = []
        for h_val, f_val in zip(wma_half, wma_full):
            if h_val is None or f_val is None:
                raw_hma.append(None)
            else:
                raw_hma.append(2 * h_val - f_val)

        # 4. Smooth Raw HMA over sqrt(length)
        final_hma = self.calculate_wma(raw_hma, sqrt_length)

        return final_hma


    def calculate_adx(self, period=9):
        """Calculates ADX (Average Directional Index) using pure Python math (Wilder's Smoothing)."""
        highs=[]
        lows=[]
        closes = []
        for candle in self.db:
            highs.append(float(candle["high"]))
            lows.append(float(candle["low"]))
            closes.append(float(candle["close"]))
        n = len(highs)
        if n < (2 * period):
            return [None] * n

        # 1. Compute True Range (TR) and Directional Movement (+DM, -DM)
        tr = [highs[0] - lows[0]]
        plus_dm = [0.0]
        minus_dm = [0.0]

        for i in range(1, n):
            up_move = highs[i] - highs[i - 1]
            down_move = lows[i - 1] - lows[i]

            p_dm = up_move if (up_move > down_move and up_move > 0) else 0.0
            m_dm = down_move if (down_move > up_move and down_move > 0) else 0.0

            tr_val = max(
                highs[i] - lows[i],
                abs(highs[i] - closes[i - 1]),
                abs(lows[i] - closes[i - 1]),
            )

            tr.append(tr_val)
            plus_dm.append(p_dm)
            minus_dm.append(m_dm)

        # 2. Smooth TR, +DM, -DM using Wilder's Smoothing
        smoothed_tr = [None] * n
        smoothed_p_dm = [None] * n
        smoothed_m_dm = [None] * n

        # First smoothed value is the simple sum over the first 'period'
        smoothed_tr[period] = sum(tr[1 : period + 1])
        smoothed_p_dm[period] = sum(plus_dm[1 : period + 1])
        smoothed_m_dm[period] = sum(minus_dm[1 : period + 1])

        for i in range(period + 1, n):
            smoothed_tr[i] = (
                smoothed_tr[i - 1] - (smoothed_tr[i - 1] / period) + tr[i]
            )
            smoothed_p_dm[i] = (
                smoothed_p_dm[i - 1] - (smoothed_p_dm[i - 1] / period) + plus_dm[i]
            )
            smoothed_m_dm[i] = (
                smoothed_m_dm[i - 1]
                - (smoothed_m_dm[i - 1] / period)
                + minus_dm[i]
            )

        # 3. Compute +DI, -DI, and DX
        dx = [None] * n
        for i in range(period, n):
            if smoothed_tr[i] is None or smoothed_tr[i] == 0:
                continue

            p_di = 100.0 * (smoothed_p_dm[i] / smoothed_tr[i])
            m_di = 100.0 * (smoothed_m_dm[i] / smoothed_tr[i])

            di_sum = p_di + m_di
            dx[i] = 100.0 * (abs(p_di - m_di) / di_sum) if di_sum != 0 else 0.0

        # 4. Compute ADX (Wilder's Smoothing of DX)
        adx = [None] * n
        start_idx = 2 * period - 1

        if start_idx < n:
            valid_dx = dx[period : start_idx + 1]
            if None not in valid_dx:
                adx[start_idx] = sum(valid_dx) / period

                for i in range(start_idx + 1, n):
                    if adx[i - 1] is not None and dx[i] is not None:
                        adx[i] = ((adx[i - 1] * (period - 1)) + dx[i]) / period

        return adx




    def calculate_smi(self,candles, period=10, smooth=3):
        """
        TradingView Stochastic Momentum Index (SMI)

        candles = [
            {"high": ..., "low": ..., "close": ...},
            ...
        ]

        Returns:
            list of SMI values
            None until enough historical data is available
        """

        n = len(candles)
        smi = [None] * n

        if n < period:
            return smi

        high = [float(c["high"]) for c in candles]
        low = [float(c["low"]) for c in candles]
        close = [float(c["close"]) for c in candles]

        # EMA that starts only when the required data exists
        def ema(values, length):
            result = [None] * len(values)
            alpha = 2 / (length + 1)

            first = next(
                (i for i, x in enumerate(values) if x is not None),
                None
            )

            if first is None:
                return result

            result[first] = values[first]

            for i in range(first + 1, len(values)):
                if values[i] is not None:
                    result[i] = (
                        alpha * values[i]
                        + (1 - alpha) * result[i - 1]
                    )

            return result

        # TradingView ta.highest() / ta.lowest()
        highest = [None] * n
        lowest = [None] * n

        for i in range(period - 1, n):
            highest[i] = max(high[i - period + 1:i + 1])
            lowest[i] = min(low[i - period + 1:i + 1])

        # relativeRange and highestLowestRange
        relative_range = [None] * n
        highest_lowest_range = [None] * n

        for i in range(period - 1, n):
            relative_range[i] = (
                close[i] - (highest[i] + lowest[i]) / 2
            )

            highest_lowest_range[i] = (
                highest[i] - lowest[i]
            )

        # emaEma(relativeRange, smooth)
        rr_ema1 = ema(relative_range, smooth)
        rr_ema2 = ema(rr_ema1, smooth)

        # emaEma(highestLowestRange, smooth)
        range_ema1 = ema(highest_lowest_range, smooth)
        range_ema2 = ema(range_ema1, smooth)

        # TradingView SMI
        for i in range(n):
            if rr_ema2[i] is not None and range_ema2[i] is not None:
                if range_ema2[i] != 0:
                    smi[i] = 200 * rr_ema2[i] / range_ema2[i]
        self.smi = smi 
        return smi

    def stochastic_rsi(self,db, rsi_length=14, stoch_length=14,smooth_k=3, smooth_d=3):
        """
        db: list of candle dictionaries containing 'close'

        Returns:
            k_line: list of %K values
            d_line: list of %D values

        TradingView default settings:
            RSI Length = 14
            Stochastic Length = 14
            K Smoothing = 3
            D Smoothing = 3
        """


        close = pd.Series(
            [float(c["close"]) for c in db],
            dtype="float64"
        )

        # 1. Calculate RSI using Wilder's RMA
        delta = close.diff()

        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.ewm(
            alpha=1 / rsi_length,
            min_periods=rsi_length,
            adjust=False
        ).mean()

        avg_loss = loss.ewm(
            alpha=1 / rsi_length,
            min_periods=rsi_length,
            adjust=False
        ).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))

        # Handle zero-loss and zero-gain edge cases
        rsi = rsi.mask((avg_loss == 0) & (avg_gain > 0), 100.0)
        rsi = rsi.mask((avg_gain == 0) & (avg_loss > 0), 0.0)

        # 2. Stochastic applied to RSI
        lowest_rsi = rsi.rolling(
            window=stoch_length,
            min_periods=stoch_length
        ).min()

        highest_rsi = rsi.rolling(
            window=stoch_length,
            min_periods=stoch_length
        ).max()

        rsi_range = highest_rsi - lowest_rsi

        stoch_rsi = (
            (rsi - lowest_rsi) / rsi_range.replace(0, np.nan)
        ) * 100

        # 3. Smooth %K and %D using SMA
        k_line = stoch_rsi.rolling(
            window=smooth_k,
            min_periods=smooth_k
        ).mean()

        d_line = k_line.rolling(
            window=smooth_d,
            min_periods=smooth_d
        ).mean()

        return k_line.tolist(), d_line.tolist()
    def GET_MANUAL_PICTURE(self,type,signal,candles, entry_index, entry_price, tp_price, sl_price,rectangle_width=10,take_picture_only=False,price_min_=None,price_max_=None,lines=None):
      try:
        print("hello inside")
        fig, ax = plt.subplots(figsize=(16, 9))

        # --------------------------------------------------
        # Background
        # --------------------------------------------------
        fig.patch.set_facecolor("#131722")
        ax.set_facecolor("#131722")

        # --------------------------------------------------
        # Draw candles
        # --------------------------------------------------
        candle_width = 0.65
        print(len(candles))
        print("-------------")
        for i, candle in enumerate(candles):

            o = float(candle["open"])
            h = float(candle["high"])
            l = float(candle["low"])
            c = float(candle["close"])

            # Bullish / bearish
            if c >= o:
                color = "#26a69a"
            else:
                color = "#ef5350"

            # ---------------------------
            # Wick
            # ---------------------------
            ax.plot(
                [i, i],
                [l, h],
                color=color,
                linewidth=1.2,
                zorder=1
            )

            # ---------------------------
            # Body
            # ---------------------------
            body_bottom = min(o, c)
            body_height = abs(c - o)

            # Prevent zero-height candle bodies
            if body_height == 0:
                body_height = 0.000000000000000000001

            ax.add_patch(
                Rectangle(
                    (i - candle_width / 2, body_bottom),
                    candle_width,
                    body_height,
                    facecolor=color,
                    edgecolor=color,
                    linewidth=1,
                    zorder=2
                )
            )
        if lines:
            for price, col in lines:
                ax.hlines(float(price), -1, len(candles) + 2,
                          colors=col, linestyles="-", linewidth=1.5, zorder=4)
                ax.text(len(candles) + 1.8, float(price), f"{float(price):.6f}",
                        color=col, fontsize=10, ha="right", va="bottom")
        # --------------------------------------------------
        # TP / SL rectangle
        # --------------------------------------------------

        # Rectangle extends from entry candle into future
        x_start = entry_index - 0.5
       # x_end = entry_index + rectangle_width
        x_end = min(entry_index + rectangle_width,len(candles) - 1)

        # ---------------------------
        # TP rectangle
        # ---------------------------
        if take_picture_only==False:

            tp_top = max(tp_price, entry_price)
            tp_bottom = min(tp_price, entry_price)

            ax.add_patch(
            Rectangle(
                (x_start, tp_bottom),
                x_end - x_start,
                tp_top - tp_bottom,
                facecolor="#00ff00",
                edgecolor="#b000ff",
                linewidth=2,
                alpha=0.45,
                zorder=3
            )
        )

        # ---------------------------
        # SL rectangle
        # ---------------------------
            sl_top = max(sl_price, entry_price)
            sl_bottom = min(sl_price, entry_price)

            ax.add_patch(
            Rectangle(
                (x_start, sl_bottom),
                x_end - x_start,
                sl_top - sl_bottom,
                facecolor="#ff5555",
                edgecolor="#b000ff",
                linewidth=2,
                alpha=0.45,
                zorder=3
            )
        )

        # --------------------------------------------------
        # Entry line
        # --------------------------------------------------
            calc =entry_price+(tp_price-entry_price)/2
            ax.hlines(
            float(calc),
            x_start,
            x_end,
            colors="white",
            linestyles="--",
            linewidth=1,
            alpha=0.7
        )
           
####################
            ax.hlines(
            entry_price,
            x_start,
            x_end,
            colors="white",
            linestyles="--",
            linewidth=1,
            alpha=0.7
        )
            ax.text(
            x_end ,#+ 0.2,
            entry_price,
            f"BE {entry_price:.6f}",
            color="white",
            fontsize=10,
            verticalalignment="center"
        )
            ##################

        # --------------------------------------------------
        # TP / SL labels
        # --------------------------------------------------
            ax.text(
            x_end ,#+ 0.2,
            tp_price,
            f"TP {tp_price:.6f}",
            color="white",
            fontsize=10,
            verticalalignment="center"
        )

            ax.text(
            x_end ,#+ 0.2,
            sl_price,
            f"SL {sl_price:.6f}",
            color="white",
            fontsize=10,
            verticalalignment="center"
        )

        # --------------------------------------------------
        # Formatting
        # --------------------------------------------------

        ax.set_xlim(-1, len(candles) + 2)

        # Price range
        all_prices = []

        for c in candles:
            all_prices.extend([
                float(c["high"]),
                float(c["low"])
            ])
        if take_picture_only==False:
            all_prices.extend([
                tp_price,
                sl_price,
                entry_price
            ])
        if lines:
            all_prices.extend([float(p) for p, _ in lines])
        if self.result_byID ==True:
           # all_prices.append(price_min_)
            #all_prices.append(price_max_)

            price_min = min(all_prices)
            price_max = max(all_prices)
        else :
            price_min = min(all_prices)
            price_max = max(all_prices)
            self.price_min=price_min
            self.price_max=price_max

        padding = (price_max - price_min) * 0.05

        ax.set_ylim(
            price_min - padding,
            price_max + padding
        )
        print("hihihihi")

        # Grid
        ax.grid(
            True,
            color="#2a2e39",
            linewidth=0.8,
            alpha=0.8
        )

        # Remove unnecessary borders
        ax.spines["top"].set_visible(False)
        ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_visible(False)
        ax.spines["right"].set_visible(False)

        # Tick colors
        ax.tick_params(
            colors="#b2b5be",
            labelsize=10
        )

        # Price axis on right
        ax.yaxis.tick_right()
        # Remove x labels
        ax.set_xticks([])
        ax.set_title(
        "{} - {} |  {}".format(self.symbol,self.tfcc,type),
        color="white",
        fontsize=16,
        fontweight="bold",
        pad=15
    )

        plt.tight_layout()

        plt.savefig(
        "{}.png".format(signal),
        dpi=300,
        bbox_inches="tight"
    )
        return(True)
  #  plt.show()
      except Exception as e :print(e)

 
 
    def send_two_photos(self,token, chat_id, photo1, photo2, caption=""):
        """
        Sends 2 local images as ONE album message with a caption.
        token   : your bot token from @BotFather
        chat_id : your chat / group / channel id
        photo1, photo2 : file paths (e.g. "chart1.png")
        caption : text shown under the album (max 1024 characters)
        Returns Telegram's JSON response (check result["ok"]).
        """
        url = "https://api.telegram.org/bot{}/sendMediaGroup".format(token)
     
        media = [
            {"type": "photo", "media": "attach://p1", "caption": caption},
            {"type": "photo", "media": "attach://p2"},
        ]
     
        with open(photo1, "rb") as f1, open(photo2, "rb") as f2:
            r = requests.post(
                url,
                data={"chat_id": chat_id, "media": json.dumps(media)},
                files={"p1": f1, "p2": f2},
                timeout=30,
            )
        return r.json()
     
    def CHECK_FVG_AVAILABILITY(self,management,timing___,pic,result_byID=False,send_confirmation=False,generate_only=False):
      already_alerted_started_ok =False
      self.db=[]
      ssxx = self.PREPARE_REQUEST()
      while True:
       try:
        if pic==False:
            while pause ==True:
                time.sleep(5)
                continue
        #self.db=[]
        print("running iteration ....")
        
        #if management[self.symbol]==False:return
        #self.tf=60
        
        #ssxx = self.PREPARE_REQUEST()
        ################################
       # fvgaps=  self.detect_fvgs(self.db)
        #print(self.ltf_periode)
#        ltf = self.calculate_hma_base(periode=self.ltf_periode)
        #
      #  self.calculate_hma_base3()
      #  self.calculate_hma_base4()
      #  self.calculate_sma()
        #if self.adx_periode !=0:
         #   adxdb = self.calculate_adx(period=self.adx_periode)
        #k_line, d_line = self.stochastic_rsi(self.db)

       # self.calculate_hma_base2()
        #self.calculate_hma_base3()
        #self.calculate_hma_base4()
        #self.calculate_sma2()
        #######################
        if ssxx==False:
            time.sleep(5)
            return 
        elif ssxx== True:
            if send_confirmation==True:
                if already_alerted_started_ok==False:
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \n✅TRACKER STARTED ON :\nPAIRE: {}\nTIME-FRAME: {}\nFVG(inCANDLES): {}\nMIN-SL: {}\nMAX-SL: {}\nHIGHER-TF: {}\nLTF-ADX-PERIOD: {}\nADX-VAR-CHK: {}\n REFRESH(sec): {}\n-----------".format(self.symbol,self.tf,self.param,self.min_sl,self.max_sl,self.higher_tf,self.adx_periode,self.adx_var_check,timing___))
                    already_alerted_started_ok=True
                    di = {"PAIRE":self.symbol,"RUNNING":True,"TF-NAME":self.tfcc,"TIMEFRAME":self.tf,"TIMING":timing___,"SETTINGS":self.param,"MIN-SL":self.min_sl,"MAX-SL":self.max_sl,"HIGHER-TF":self.higher_tf,"ADX-LTF-PERIODE":self.adx_periode,"ADX-LTF-CHK":self.adx_var_check}
                    if di not in db_manager:
                        db_manager.append(di)
        else:
            time.sleep(30)
            continue

        print("HOHO")
        time.sleep(timing___)
        if pic ==True:
            print("lets execute ")
            spp = self.GET_MANUAL_PICTURE(type="CHART",signal="pic_{}".format(self.symbol),candles=self.db[len(self.db)-80:],entry_index=len(self.db[len(self.db)-80:]),entry_price=0,tp_price=0,sl_price=0,take_picture_only=True)
          #  print(spp)
            if spp==True: 
                                    if generate_only==True:return
                                    
                              #      TOKEN = "8953744107:AAGT84f18dCY4Lwxnam1P_TixecJ9LHDuU8"
                                 #   CHAT_ID = "-1004324675339"
                                    while True:
                                        try:
                                            url = f"https://api.telegram.org/bot{TOKEN_}/sendPhoto"  
                                            with open("pic_{}.png".format(self.symbol), "rb") as photo:
                                                r = requests.post(
                                                    url,
                                                    data={
                                                        "chat_id": CHAT_ID,
                                                        "caption":"{} - {} | INSTANT LIVE-CHART.".format(self.symbol,self.tfcc)# "     🔴➖ SELL SIGNAL DETECTED ➖🔴 \n\n * ENTRY: {} \n\n * STOP_LOSS: {} \n\n * TAKE_PROFIT1: {} \n\n * TAKE_PROFIT2: {} \n\n * RUNNER? :  AFTER TP2 \n\n➖➖➖➖(ID: {})➖➖➖➖".format(round(st,5),round(sl,5),round(tp1,5),round(tp2,5),str(id__)),
                                                        # "parse_mode": "Markdown"
                                                    },
                                                    files={
                                                        "photo": photo
                                                    }
                                                ).json()
                                                
                                                if r["ok"]==True:

                                                        #ALREADY_ALERTED_TRADES.append(id__)
                                                        break
                                        except Exception as e :  print("RECIVED RSP" +str(e));time.sleep(10)

            else:
                REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&parse_mode=Markdown&text=[········🔥MARKETS_TRACKER_BOT🔥········](https://t.me/MARKETS_SIGNALS) \nERROR OCCURED WHEN TRYING TO GENERTE THE PICTURE , PLEASE RETRY AGAIN !")
            return True
        ##############################################################################################################################################################
        if result_byID==True:
            self.result_byID=True
            print("ehlo")
           # ind = self.db.index(self.start)
            #print(ind)
            entry= db_trades[self.start]["ENTRY"]
            tp2= db_trades[self.start]["TP2"]
            sl = db_trades[self.start]["STOP-LOSS"]
            trade_closed =False
            for cndl in self.db[0:80]:
                if db_trades[self.start]["TRADE-TYPE"]=="BUY_TRADE" :
                    if float(cndl["high"]) >= tp2:
                        ind = self.db.index(cndl)
                        print(float(cndl["high"]))
                        print(ind)
                        print(cndl)
                        print("-----")
                        trade_closed=True
                        break
                    elif float(cndl["low"])<=sl:
                        ind = self.db.index(cndl)
                        trade_closed=True
                        break
                    else:
                        ind = self.db.index(cndl)
                else:
                    if float(cndl["low"]) <= tp2:
                        ind = self.db.index(cndl)
                        trade_closed=True
                        break
                    elif float(cndl["high"])>=sl:
                        ind = self.db.index(cndl)
                        trade_closed=True
                        break
                    else:
                        ind = self.db.index(cndl)
            #if ind <10:
            #    ind =10 
            ind =ind
            print(ind)


            #tt__ = len(self.db)
            #result_counter = 80-tt__
            try:
                end_trade_cndl=self.db[ind]
                ind=ind#+1
                print("validated_with +1 ")
                print(end_trade_cndl)
            except:
                end_trade_cndl=self.db[ind]
                print("validated normally ")
                print(end_trade_cndl)
                pass

            old_start=self.start
            print(len(self.db))
            #if len(self.db)<80:
            #    cbi =  liss[self.tf]
             #   self.start= int(old_start)-cbi
             #   self.end=int(self.db[ind]["time"])
            #    self.db=[]
            #    self.PREPARE_REQUEST()
            #    self.db=self.db
            #    ind = self.db.index(end_trade_cndl)
            #    print("++++++++++++++++++++++++++++++")
             #   print(len(self.db))
             #   new_indox_final=len(self.db)#self.db.index(self.db[ind])
             #   for i in self.db :
             #       if str(i["time"]) ==str(old_start):
             ##           print("ehkiiiiiii")
             #           new_indox_start=self.db.index(i)
              #          print(new_indox_start)
              #          break
            if True : 
                cbi =  liss[self.tf]
                self.start= int(old_start)-cbi
                self.end=int(self.db[ind]["time"])
                self.db=[]
                self.PREPARE_REQUEST()
                self.db=self.db
                ind = len(self.db)#self.db.index(end_trade_cndl)
                print(ind)
                print("ehlolaaaaaaaaaaaaaaaaaaaaa")
                self.db=self.db[0:ind]
                self.db=self.db[len(self.db)-80:]
                print(len(self.db))
                self.db[-1]=end_trade_cndl
                print("Pppppppppppppppppppppp")
                print(self.db[-1])
                new_indox_final=len(self.db)#self.db.index(end_trade_cndl)
                for i in self.db:
                    if str(i["time"]) == str(old_start):
                        new_indox_start=self.db.index(i)
                        break
                self.start=old_start




               


                










            print("hiiiihahahahhahiiihahahah")
            print(ind)
            pp = self.GET_MANUAL_PICTURE(type=db_trades[old_start]["TRADE-TYPE"],signal="{}_{}".format(self.symbol,db_trades[old_start]["TRADE-TYPE"]),candles=self.db,entry_index=new_indox_start,entry_price=entry,tp_price=tp2,sl_price=sl,rectangle_width=new_indox_final,take_picture_only=False,price_min_=None,price_max_=None)
            if pp==True:
                                #    TOKEN = "8953744107:AAGT84f18dCY4Lwxnam1P_TixecJ9LHDuU8"
                              #      CHAT_ID = "-1004324675339"
                                    while True:
                                        try:

                                            url = f"https://api.telegram.org/bot{TOKEN_}/sendPhoto"
                                            with open("{}_{}.png".format(self.symbol,db_trades[self.start]["TRADE-TYPE"]), "rb") as photo:
                                                if db_trades[self.start]["TRADE-TYPE"]=="SELL_TRADE":
                                                    data={
                                                        "chat_id": CHAT_ID,
                                                        "caption": "🔴 TRADING RESULT FOR THE TRADE (ID: {}) SELL {} | {} ".format(self.start,self.symbol,self.tfcc),
                                                        # "parse_mode": "Markdown"
                                                        }
                                                else :
                                                    data={
                                                        "chat_id": CHAT_ID,
                                                        "caption": "🟢 TRADING RESULT FOR THE TRADE (ID: {}) BUY {} | {} ".format(self.start,self.symbol,self.tfcc),
                                                        # "parse_mode": "Markdown"
                                                        }
                                                r = requests.post(
                                                    url,
                                                    data=data,
                                                    files={
                                                        "photo": photo
                                                    }
                                                ).json()
                                                if r["ok"]==True:
                                                       # with open("TRADES.json","w") as w :         
                                                        #    db_trades[id__]={"TRADE-TYPE":"BUY_TRADE","PAIRE":self.symbol,"TIME-FRAME":self.tf,"ENTRY":round(,5),"STOP-LOSS":round(sl,5),"TP1":round(tp1,5),"TP2":round(tp2,5)}
                                                         #   w.write(json.dumps(db_trades))
                                                        #ALREADY_ALERTED_TRADES.append(id__)
                                                        break
                                        except Exception as e : print("RECIVED RSP" +str(e))

                                    return



        ##################################################################################################################

        if management not in db_manager:return
     #   self.calculate_hma_base()
        #self.calculate_sma()
     #   self.calculate_hma_base2()#update thehre 
     #   self.calculate_sma2()
    #    adxdb = self.calculate_adx()
       # print(adxdb)
      #  print(self.hma_values)
      #  print(self.sma_values)

        ################################
#        base_tf= self.tf
#        self.tf=higher_time_frames[base_tf].split(":")[0]
#        self.synctf=int(higher_time_frames[base_tf].split(":")[1])
#        print("motherfucker")
#        print(self.synctf)
#        print(self.tf)
        self.db=[]
        sti=liss[self.tf]
        self.start=int(time.time())-sti
        self.end=int(time.time())+8*3600
        self.PREPARE_REQUEST()
        self.db=self.db[:len(self.db)-1]
        if self.adx_periode !=0:
            adxdb = self.calculate_adx(period=self.adx_periode)
#        self.calculate_hma_base2()
#        self.calculate_sma2()
#        self.tf=base_tf


        #################################
        balance = 0
        win_trades=0
        loss_trades=0
        counter=0
        self.first_trade_timestamp=None
        #######################
        checkpoint=self.adx_periode+2
        prev_checkpoint=None
        #######################
        buy_trades=0
        sell_trades=0
        draw_counter=0
        max_drawdown=0
        max_profit=0
        profit_counter=0
        duplicated_drawdown =0
        r1_trades =0
        #------------------
        total_profit=0
        total_losses=0
        #-------------------
        be25=0
        BE =0
    #-----------------------------SELLLLLLLLLLL------------------------
        #while True:
        buffer=0
        check_buffer=None

        if True :
                    response_check = self.detect_finished_run(self.db,self.param)
                    print("RESPONSE FVGS")
                    print(response_check)
                    if response_check==None:
                        continue
                    if self.adx_periode !=0:
                        if adxdb[response_check["index"]] !=None and  adxdb[response_check["index"]] <self.adx_var_check:print("ADX BELOW VALUE");continue

                    print("BOOOOM")
                    picture_name=""
                    htf_picture="pic_{}.png".format(self.symbol)
                    caption=""
                    factor =10**6
                    id__=str(response_check["end_ctm"])
                    trade_type=""
                    if id__ in ALREADY_ALERTED_TRADES:continue
                    if response_check["direction"]=="bearish":
                        sl=float(response_check["top"])
                        entry=float(response_check["bottom"])
                        tp2=entry-(abs(sl-entry)*2)
                        if self.max_sl != 0:
                            if abs(float(entry) -  float(sl)) >self.max_sl:print("SELL TRADE SKIPPED DUE TO max SL-DISTANCE");continue
                        if self.min_sl !=0:
                            if abs(float(entry) -  float(sl)) <self.min_sl:print("SELL TRADE SKIPPED DUE TO min SL-DISTANCE");continue
                        trade_type="SELL_TRADE"
                        picture_name="SELL_{}.png".format(self.symbol)
                        caption="     🔴➖ SELL SIGNAL DETECTED ➖🔴 \n\n * ENTRY: {} \n\n * STOP_LOSS: {}  \n\n * TAKE_PROFIT2: {} \n\n * RUNNER? :  AFTER TP2 \n\n➖➖➖➖(ID: {})➖➖➖➖".format(math.trunc(entry*factor)/factor,math.trunc(sl*factor)/factor,math.trunc(tp2*factor)/factor,str(id__))
                        pp = self.GET_MANUAL_PICTURE(type="SELL TRADE",signal="SELL_{}".format(self.symbol),candles=self.db[len(self.db)-80:],entry_index=len(self.db[len(self.db)-80:])-8,entry_price=entry,tp_price=tp2,sl_price=sl,lines=[(sl, "#ff5252"),(entry, "#ff5252")])
                        if pp==True:
                            j = dbass[self.higher_tf]
                            sti=liss[self.higher_tf]
                            starts = GET_CNDLSTICKS_CHART(self.higher_tf,j,int(time.time())-sti,int(time.time())+ 3600*8,self.symbol,PARAM=None)
                            stis = threading.Thread(target=starts.CHECK_FVG_AVAILABILITY,args=(db_manager,0,True,False,False,True))
                            stis.start()
                            stis.join()

                            
                    if response_check["direction"]=="bullish":
                        sl=float(response_check["bottom"])
                        entry=float(response_check["top"])
                        tp2=entry+(abs(sl-entry)*2)
                        if self.max_sl != 0:
                            if abs(float(entry) -  float(sl)) >self.max_sl:print("BUY TRADE SKIPPED DUE TO max SL-DISTANCE");continue
                        if self.min_sl !=0:
                            if abs(float(entry) -  float(sl)) <self.min_sl:print("BUY TRADE SKIPPED DUE TO min SL-DISTANCE");continue
                        trade_type="BUY_TRADE"
                        caption="     🟢➖ BUY SIGNAL DETECTED ➖🟢 \n\n * ENTRY: {} \n\n * STOP_LOSS: {}  \n\n * TAKE_PROFIT2: {} \n\n * RUNNER? :  AFTER TP2 \n\n➖➖➖➖(ID: {})➖➖➖➖".format(math.trunc(entry*factor)/factor,math.trunc(sl*factor)/factor,math.trunc(tp2*factor)/factor,str(id__))
                        picture_name="BUY_{}.png".format(self.symbol)
                        pp = self.GET_MANUAL_PICTURE(type="BUY TRADE",signal="BUY_{}".format(self.symbol),candles=self.db[len(self.db)-80:],entry_index=len(self.db[len(self.db)-80:])-8,entry_price=entry,tp_price=tp2,sl_price=sl,lines=[(sl, "#00e676"),(entry, "#00e676")])   # red line)
                        if pp==True:
                            j = dbass[self.higher_tf]
                            sti=liss[self.higher_tf]
                            startb = GET_CNDLSTICKS_CHART(self.higher_tf,j,int(time.time())-sti,int(time.time())+ 3600*8,self.symbol,PARAM=None)
                            stib = threading.Thread(target=startb.CHECK_FVG_AVAILABILITY,args=(db_manager,0,True,False,False,True))
                            stib.start()
                            stib.join()
                    keyboard = {
                                "inline_keyboard": [
                                    [
                                        {
                                            "text": "🔔SET-ALERT {} | {} 🔔".format(self.symbol,math.trunc(entry*factor)/factor),
                                            "callback_data": "/set_price_alert {} {} {} {}".format(self.symbol,math.trunc(entry*factor)/factor,3,60)
                                        }
                                    ]
                                ]
                            }
                    ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&reply_markup="+json.dumps(keyboard)+"&text=➖➖➖➖➖➖➖➖➖")
                    rs = self.send_two_photos(TOKEN_,CHAT_ID,picture_name,htf_picture,caption=caption)
                    if rs["ok"]==True: 
                            #print(rs)
                            #message_id = str(rs["result"][0]["message_id"])
                            #print(message_id)
                        #if response_check not in ALREADY_ALERTED_TRADES:
                            ######################################################################
                            
                            #ssd = REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/editMessageReplyMarkup?chat_id="+CHAT_ID+"&message_id="+message_id+"&reply_markup="+json.dumps(keyboard))
                            #print(ssd.text)
                            #ssd= REQUEST_("https://api.telegram.org/bot"+TOKEN_+"/sendMessage?chat_id="+CHAT_ID+"&reply_markup="+json.dumps(keyboard)+"&text=➖➖➖➖➖➖➖➖➖")
                            ###########################################################################
                            ALREADY_ALERTED_TRADES.append(id__)
                            with open("TRADES.json","w") as w :         
                                db_trades[id__]={"TRADE-TYPE":trade_type,"PAIRE":self.symbol,"TIME-FRAME":self.tf,"ENTRY":math.trunc(entry*factor)/factor,"STOP-LOSS":math.trunc(sl*factor)/factor,"TP2":math.trunc(tp2*factor)/factor,"PR_min":self.price_min,"PR_max":self.price_max}
                                w.write(json.dumps(db_trades))
                                GITHUB_FILE(update=True,data=json.dumps(db_trades),name="TRADES")
       except Exception as e :
        error = traceback.format_exc()
        print("ERROR IN WHOLE FUNCTION "+str(error))
        #if 


                

                














       # sell_trades+=(counter-buy_trades)
     #   average_win=total_profit/win_trades
      #  average_loss=total_losses/loss_trades
        #win_rate=(win_trades/counter)*100
        #loss_rate=(loss_trades/counter)*100
        #expectency=((win_rate/100)*average_win)-(average_loss*(loss_rate/100))
        #profit_factor = (100*win_trades)/(50*loss_trades)
#################################################################################
        #print("\033[33m|--------------------------------\033[36mSTATS OF THE BACKTEST\033[33m ---------------------")
                                                                                                              
       # print("\033[37m|TOTAL BALANCE AFTER \033[32m{} \033[37mTRADES  WAS \033[32m{} $".format(str(counter),str(balance)))
       # print("\033[37m|RATIO GAIN/PERTE : \033[32m{} \033[37mWINNERS | \033[32m{} \033[37mLOSSERS IN TOTAL OF\033[33m {} \033[37m| BE : \033[32m{}".format(str(win_trades),str(loss_trades),str(counter),str(be25)))
       # print("\033[37m|ASSET/TIME-FRAME : \033[32m{}/{} TF".format(self.symbol,self.tf))
       # print("\033[37m|BUY-TRADES : \033[32m{} \n\033[37m|SELL-TRADES: \033[32m{} ".format(str(buy_trades),str(sell_trades)))
       # print("\033[37m|WIN RATE : \033[32m"+str(int(win_rate))+ "%")
        #print("\033[37m|MAX_DRAWDOWN : \033[31m{} \033[37mTRADES".format(max_drawdown))
        #print("\033[37m|MAX_PROFIT \033[32m{} \033[37mTRADES".format(str(max_profit)))
        #print("\033[37m|PROFIT_FACTOR \033[32m{}".format(str(profit_factor)))
       # print("\033[37m|EXPECTENCY : \033[36m{}".format(expectency))
   #     print("\033[37m|AVERAGE_WIN : \033[36m{}".format(average_win))
    #    print("\033[37m|AVERAGE_LOSS: \033[36m{}".format(average_loss))


       # print("\033[37m|1R-TRADES : \033[36m{}".format(r1_trades))
        #print("\033[37m|2R-TRADES : \033[36m{}".format(counter-r1_trades-loss_trades))
    #    print("\033[37m|NUMBER OF BE: \033[36m{} | {}$".format(be25,be25*25))
    #    print("\033[37m|BACKTEST FROM :  \033[32m{}  \033[37mTO :  \033[32m{}\033[37m".format(str(self.first_trade_timestamp),str(end_trade_timestamp) ))
   #     print("\033[33m-----------------------------------------------------------------------------\033[37m")

       # print(buffer)
        #print(loss_times)
        #print(win_signature)









         #print("STARTING BALANCE : 0$ FINAL BALANCE AFTER ALL TRADES WAS : "+str(total_balance)+"$")
         #win_rate=(win_trades/counter)*100
         #print(win_rate)
        # print("TOTAL-TRADES:"+str(counter)+" | WINNERS:"+str(win_trades)+" | LOSSERS:"+str(loss_trades )+" | WINRATE: "+str(win_rate))
         #print("DRAWDOWN : {} : WITH TOTAL PERPETUAL LOSS OF {} $ ".format(max_drawdown/50,max_drawdown))
         #print("MOYENNE DE BODY DES WINING TRADES WAS : ",moy/tt)
         #print(tt)
           # if stop_distance>0:

            #space = round((abs((float(i["open"])-float(i["close"]))/float(i["open"]))*100),2)
#            
  
#                     input()
#                     print("\033[0m_____________________________________________________") 
 #                    print(st)
#                     print(end)
#                     input()
#                     print(i)
#                       print("semi fvg")
 #                       if  total_db[next_cndl]["high"] not in rng: 
  #                          print ("FVG FOUND : ",i)

timeframes=[
{"name":"30M","value":60},
#{"name":"30M","value":30},
#{"name":"1H","value":1*60},
#{"name":"4H","value":4*60}
]
#xauusd >=12:3       1754065205   307 trades  61%/70%  4 drawdown of 200$ 
#XAG 0.5|0.1    bad    >>    <=0.7|0.1        59%/73%  261 trades    1754065205
#eurusd <=0.00180:0.00030     1754065205  364 TRADES  56%|71%
#usdjpy <=0.450| 0.1   1754065205 239 trades / 76% |57% 
#with open("config.json","r") as r :
 #    paires =json.loads(r.read())
#paires =["XAUUSD"] #,"NZDJPY","USDCAD","USDCHF","USDMXN","USDGBP"]
#for pair in paires:
#    for tf in timeframes :
#        print("\033[37m----------------- \033[36m| \033[33m\033[41m{}\033[40m \033[36m|\033[33m\033[41m {} \033[36m\033[40m|\033[40m\033[37m ---------------".format(pair,tf["name"]))
      #  print("STARTING WITH TF  ",tf)
 #       starter = GET_CNDLSTICKS_CHART(tf["value"],1704114000,int(time.time()),pair)
      #  starter.PREPARE_REQUEST()
  #      starter.CHECK_FVG_AVAILABILITY()
   # break
#1704114000: 2024
#1754065205 1 ans august

try:
    open("db.json","r")
except FileNotFoundError:
    with open("db.json","w") as w :
        w.write("[]")
#######################
response0= GITHUB_FILE(update=False,data=None,name="TRADES")
with open("TRADES.json","w") as w :
        w.write(json.dumps(response0))
#######################
try:
    open("TRADES.json","r")
except FileNotFoundError:
    with open("TRADES.json","w") as w :
        w.write("{}")
with open("TRADES.json","r") as r :
    db_trades =json.loads(r.read())
    #db_trades={1788310620: {"TRADE-TYPE":"BUY_TRADE","PAIRE":"XAUUSD","TIME-FRAME":1,"ENTRY":round(4317.74,5),"STOP-LOSS":round(4314.59,5),"TP1":round(4313.38,5),"TP2":round(4323.35,5)}}
    #print(db_trades)
####################################
response1= GITHUB_FILE(update=False,data=None,name="db")
with open("db.json","w") as w :
        w.write(json.dumps(response1))

####################################
with open("db.json","r") as r :
    dito =json.loads(r.read())
    db_manager=dito
    print(db_manager)
    for runner  in dito :
            if runner["RUNNING"]==False:pause=True
            sti=liss[runner["TIMEFRAME"]]
            starter = GET_CNDLSTICKS_CHART(runner["TIMEFRAME"],runner["TF-NAME"],int(time.time())-sti,int(time.time())+8*3600,runner["PAIRE"],runner["SETTINGS"],runner["MIN-SL"],runner["MAX-SL"],runner["HIGHER-TF"],runner["ADX-LTF-PERIODE"],runner["ADX-LTF-CHK"])
            sti = threading.Thread(target=starter.CHECK_FVG_AVAILABILITY,args=(runner,runner["TIMING"],False))
            sti.start()
#####################################
response2= GITHUB_FILE(update=False,data=None,name="DB_WAITLIST_ALERTS")
PRICE_ALERTS_DB=response2
for  alert_ in PRICE_ALERTS_DB:
    luncher=threading.Thread(target=PRICE_ALERT,args=(alert_["PAIRE"],alert_["PRICE"],alert_["MAX-ALERTS"],alert_["INTERVAL"],alert_))
    luncher .start()
####################################
response3= GITHUB_FILE(update=False,data=None,name="REMAINDER")
if response3["time"]!=None:
    REMAINDER["time"]=response3["time"]
    REMAINDER["Notice"]=response3["Notice"]
    odd=threading.Thread(target=REMAINDER_BY_TIMING)
    odd.start()


####################################
MAIN_TELEGRAM_RESPONDER()
