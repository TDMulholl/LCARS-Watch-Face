"""Writes watchface.xml, the whole design. Run: python3 tools/generate_face.py"""
import pathlib
C=lambda i:f"[CONFIGURATION.themeColor.{i}]"   # 0 orange 1 lilac 2 periwinkle 3 tan 4 rust
BK="#000000"
o=[];ind=2
def w(s):o.append("  "*ind+s)
def sect(t):o.append("");w(f"<!-- {t} -->")
def rect(x,y,ww,h,c,extra=""):
    b=f'<Rectangle x="{x}" y="{y}" width="{ww}" height="{h}"><Fill color="{c}"/>{extra}</Rectangle>';w(b)
def rr(x,y,ww,h,r,c):w(f'<RoundRectangle x="{x}" y="{y}" width="{ww}" height="{h}" cornerRadiusX="{r}" cornerRadiusY="{r}"><Fill color="{c}"/></RoundRectangle>')
def draw(name,body,x=0,y=0,ww=450,h=450,inner="",pre=""):
    global ind
    w(f'<PartDraw name="{name}" x="{x}" y="{y}" width="{ww}" height="{h}"{pre}>');ind+=1
    if inner:w(inner)
    body();ind-=1;w('</PartDraw>')
def esc(s):return s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def text(x,y,ww,h,size,color,content,params=(),align="START",font="antonio_regular",inner="",alpha=None):
    global ind
    a=f' alpha="{alpha}"' if alpha is not None else ''
    w(f'<PartText x="{x}" y="{y}" width="{ww}" height="{h}"{a}>');ind+=1
    if inner:w(inner)
    body=content
    if params: body="<Template>"+content+"".join(f'<Parameter expression="{esc(p)}"/>' for p in params)+"</Template>"
    if any(k in str(params) for k in("DAY_OF_WEEK_S","MONTH_S","COMPLICATION")): body=f"<Upper>{body}</Upper>"
    w(f'<Text align="{align}" ellipsis="TRUE" maxLines="1"><Font family="{font}" size="{size}" color="{color}">{body}</Font></Text>')
    ind-=1;w('</PartText>')
def group(name,x,y,ww,h,body,inner="",alpha=None):
    global ind
    a=f' alpha="{alpha}"' if alpha is not None else ''
    w(f'<Group name="{name}" x="{x}" y="{y}" width="{ww}" height="{h}"{a}>');ind+=1
    if inner:w(inner)
    body();ind-=1;w('</Group>')
def tap(name,x,y,ww,h,target):
    w(f'<PartDraw name="{name}" x="{x}" y="{y}" width="{ww}" height="{h}"><Launch target="{target}"/><Rectangle x="0" y="0" width="{ww}" height="{h}"><Fill color="#00000000"/></Rectangle></PartDraw>')
HIDE='<Variant mode="AMBIENT" target="alpha" value="0"/>'
SHOW='<Variant mode="AMBIENT" target="alpha" value="255"/>'
STAR='numberFormat("00000.0", [YEAR_S] * 1000 + ([DAY_OF_YEAR] - 1 + [SECONDS_IN_DAY] / 86400) * 1000 / 366)'
W=92
FOOT=450
DAILY="com.samsung.android.wear.shealth/com.samsung.android.wear.shealth.complications.dailyactivity.DailyActivityComplicationProviderService"
WORKOUT="com.samsung.android.wear.shealth/com.samsung.android.wear.shealth.app.exercise.view.ExerciseListActivity"
def frame():
    sect("Upper frame: column sweeping into a horizontal bar")
    def b():
        rr(0,40,200,112,46,C(1)); rect(0,40,W,60,C(1)); rect(150,130,66,22,C(1))
        rr(W,20,220,112,24,BK); rect(W,20,220,40,BK); rect(200,20,112,112,BK)
        rect(0,0,W,79,C(3)); rect(0,79,W,5,BK)
        rect(221,130,60,22,C(0)); rect(286,130,22,22,C(4)); rect(313,130,137,22,C(2))
    draw("frame_upper",b)
    sect("Lower frame: horizontal bar sweeping down into the column")
    def b():
        rr(0,158,200,140,46,C(0)); rect(0,222,W,76,C(0)); rect(150,158,66,22,C(0))
        rr(W,180,220,140,24,BK); rect(W,240,220,80,BK); rect(200,180,112,140,BK)
        rect(221,158,60,22,C(4)); rect(286,158,97,22,C(3)); rect(388,158,62,22,C(1))
        rect(0,238,W,5,BK); rect(0,243,W,50,C(2)); rect(0,293,W,5,BK); rect(0,298,W,50,C(4)); rect(0,348,W,5,BK)
    draw("frame_lower",b)
    sect("Bottom sweep: the column curving into a bar that lines up with the bars above")
    def b():
        rect(0,353,216,FOOT-353,C(3)); rr(W,300,160,107,24,BK); rect(116,300,110,107,BK)
        rect(221,407,60,FOOT-407,C(4)); rect(286,407,164,FOOT-407,C(1))
    draw("frame_bottom",b)
def labels():
    sect("Column labels")
    for y,t in((268,"WORKOUT"),(323,"ALARM")):
        text(16,y,W-20,24,15,BK,t,align="END",font="antonio_bold")
def top():
    sect("Stardate, on the TNG scale of 1000 units a year")
    text(104,30,80,18,13,C(2),"STARDATE",font="antonio_bold")
    text(104,44,140,40,29,C(0),"%s",[STAR],font="antonio_bold")
    sect("Date")
    text(104,84,150,36,25,C(1),"%s %s %s",["[DAY_OF_WEEK_S]","[DAY_Z]","[MONTH_S]"],font="antonio_bold")
def cascade():
    sect("Data cascade: numbers derived from the clock, one row lit each second")
    cols=[(258,24),(288,34),(328,46)]
    for r in range(4):
        y=52+r*18
        for hi in(0,1):
            f="antonio_bold"
            for c,(x,ww) in enumerate(cols):
                n=("00","000","0000")[c];m=(97,983,9973)[c]
                e=f'numberFormat("{n}", ([MINUTE] * {137+r*61+c*17} + [HOUR_0_23] * {211+r*29+c*7} + [DAY_OF_YEAR] * {13+r*5+c}) % {m})'
                if hi: text(x,y,ww,18,14,"#FFFFFF","%s",[e],"END",f,f'<Transform target="alpha" value="([SECOND] % 4 == {r}) ? 255 : 0"/>',alpha=0)
                else: text(x,y,ww,18,14,C((2,3,2,4)[r]),"%s",[e],"END",f)
def clock(col,font,alpha):
    global ind
    w('<DigitalClock x="104" y="176" width="266" height="124">');ind+=1
    w(f'<TimeText format="hh:mm" hourFormat="SYNC_TO_DEVICE" align="START" x="0" y="0" width="266" height="124" alpha="{alpha}"><Font family="{font}" size="114" color="{col}"/></TimeText>')
    ind-=1;w('</DigitalClock>')
def seconds():
    sect("Seconds")
    draw("seconds_block",lambda:rr(0,0,62,40,10,C(4)),374,194,62,40)
    text(374,190,62,48,31,BK,"%s",["[SECOND_Z]"],"CENTER","antonio_bold")
    draw("seconds_track",lambda:(rect(0,0,62,8,"#332222"),rect(0,0,62,8,C(4),'<Transform target="width" value="62 * ([SECOND] + 1) / 60"/>')),374,239,62,8)
    text(374,248,62,26,17,C(3),"%s",['[IS_24_HOUR_MODE] ? "24H" : ([AMPM_STATE] == 0 ? "AM" : "PM")'],"CENTER","antonio_bold")
def pill(x,y,ww,h,c,label):
    draw("pill_"+label.lower(),lambda:(rr(0,0,ww,h,h/2,c),rect(ww/2,0,ww/2,h,c)),x,y,ww,h)
    text(x+8,y,ww-13,h,15,BK,label,align="END",font="antonio_bold")
def data():
    global ind
    sect("Power")
    pill(104,303,64,26,C(1),"POWER")
    N=10;sw=16;g=3;tot=N*sw+(N-1)*g
    draw("power_track",lambda:rect(0,0,tot,26,"#2A2430"),173,303,tot,26)
    w('<Condition>');ind+=1
    w('<Expressions><Expression name="low"><![CDATA[[BATTERY_PERCENT] <= 20]]></Expression></Expressions>')
    for tag,c in(('<Compare expression="low">',"#FF3322"),("<Default>",C(2))):
        w(tag);ind+=1
        draw("power_level",lambda:rect(0,0,tot,26,c,f'<Transform target="width" value="{tot} * [BATTERY_PERCENT] / 100"/>'),173,303,tot,26)
        ind-=1;w("</Compare>" if "Comp" in tag else "</Default>")
    ind-=1;w('</Condition>')
    def gaps():
        for i in range(1,N): rect(i*sw+(i-1)*g,0,g,26,BK)
    draw("power_gaps",gaps,173,303,tot,26)
    text(364,299,58,34,22,C(3),"%s%%",["[BATTERY_PERCENT]"],font="antonio_bold")
    sect("Steps and heart rate")
    pill(104,336,64,26,C(0),"STEPS")
    text(175,331,82,36,24,C(3),"%s",["[STEP_COUNT]"],font="antonio_bold")
    pill(258,336,64,26,C(4),"PULSE")
    text(329,331,64,36,24,C(3),"%s",['round([HEART_RATE]) > 0 ? round([HEART_RATE]) : "--"'],font="antonio_bold")
def slot(i,x,ww,name,prov,body,empty,extra=""):
    global ind
    w(f'<ComplicationSlot slotId="{i}" name="{name}" displayName="@string/{name}" x="{x}" y="369" width="{ww}" height="30" supportedTypes="SHORT_TEXT RANGED_VALUE EMPTY" isCustomizable="TRUE">');ind+=1
    w(HIDE)
    w(f'<DefaultProviderPolicy defaultSystemProvider="{prov}" defaultSystemProviderType="{"EMPTY" if prov=="EMPTY" else "SHORT_TEXT"}"{extra}/>')
    w(f'<BoundingRoundBox x="0" y="0" width="{ww}" height="30" cornerRadius="13"/>')
    for t in("SHORT_TEXT","RANGED_VALUE"):
        w(f'<Complication type="{t}">');ind+=1
        body(t);ind-=1;w('</Complication>')
    w('<Complication type="EMPTY">');ind+=1
    empty();ind-=1;w('</Complication>')
    ind-=1;w('</ComplicationSlot>')
def value(t,x,ww,c):
    global ind
    T=lambda e:text(x,0,ww,30,22,c,"%s",[e],font="antonio_bold")
    if t=="SHORT_TEXT": T("[COMPLICATION.TEXT]");return
    w('<Condition>');ind+=1
    w('<Expressions><Expression name="has_text"><![CDATA[[COMPLICATION.TEXT] != null]]></Expression></Expressions>')
    w('<Compare expression="has_text">');ind+=1;T("[COMPLICATION.TEXT]");ind-=1;w('</Compare>')
    w('<Default>');ind+=1;T("round([COMPLICATION.RANGED_VALUE_VALUE])");ind-=1;w('</Default>')
    ind-=1;w('</Condition>')
def active(t):
    pill(0,2,64,26,C(2),"ACTIVE")
    if t: value(t,71,75,C(3))
    else: text(71,0,75,30,18,C(3),"SET",font="antonio_bold")
def notifications():
    sect("Unread notifications, marked with a bell")
    def bell():
        rr(0,0,64,26,13,C(1)); rect(32,0,32,26,C(1))
    draw("pill_notifications",bell,258,371,64,26)
    w('<PartImage name="bell" x="295" y="373" width="22" height="22"><Image resource="bell"/></PartImage>')
    text(329,369,42,30,22,C(3),"%s",['[UNREAD_NOTIFICATION_COUNT] > 99 ? "99+" : [UNREAD_NOTIFICATION_COUNT]'],font="antonio_bold")
def interactive():
    frame();labels();top();cascade();sect("Time");clock(C(3),"antonio_bold",255);seconds();data();notifications()
    sect("Tap targets (invisible)")
    tap("tap_workout",0,243,W,50,WORKOUT);tap("tap_alarm",0,298,W,50,"ALARM")
    tap("tap_calendar",104,30,150,90,"CALENDAR");tap("tap_battery",104,301,318,30,"BATTERY_STATUS");tap("tap_heart",258,334,136,32,"HEALTH_HEART_RATE")
def ambient():
    def b():
        rr(0,40,200,112,46,C(1));rr(3,37,200,112,43,BK);rect(0,0,W,106,BK);rect(154,40,60,112,BK)
        rr(0,158,200,140,46,C(0));rr(3,161,200,140,43,BK);rect(0,206,W,100,BK);rect(154,150,60,160,BK)
        rect(154,149,140,3,C(1));rect(154,158,140,3,C(0))
        rect(299,149,151,3,C(2));rect(299,158,151,3,C(1))
        rect(0,0,450,450,"#A3000000")  # dims the frame; the text below sets its own alpha
    draw("ambient_frame",b)
    text(104,44,140,40,29,C(0),"%s",[STAR.replace("SECONDS_IN_DAY","HOUR_0_23").replace("86400","24")],alpha=166)
    text(104,84,150,36,25,C(1),"%s %s %s",["[DAY_OF_WEEK_S]","[DAY_Z]","[MONTH_S]"],alpha=172)
    clock(C(3),"antonio_regular",217)
    text(104,303,120,34,22,C(2),"PWR %s%%",["[BATTERY_PERCENT]"],alpha=178)
themes=[("tng","99CCFF",["#FF9900","#CC99CC","#9999FF","#FFCC99","#CC6666"]),
("nemesis","",["#6699FF","#99AADD","#4D88E6","#CCDDFF","#FF9966"]),
("red_alert","",["#FF3322","#DD6655","#CC3333","#FFBBAA","#FF7755"]),
("vaporwave","",["#FF5FB0","#A56BFF","#2FD9FF","#FFCDEE","#FF9E7A"]),
("outrun_sunset","",["#FF2975","#9A3CFF","#F222FF","#FFD319","#FF901F"]),
("outrun_grid","",["#FF2975","#9A3CFF","#3D74FF","#3DF5FF","#FFB01F"])]
o.append('''<?xml version="1.0" encoding="utf-8"?>
<!-- LCARS watch face, Watch Face Format version 1 (Wear OS 4 and later).
     Coordinates are on a 450 x 450 canvas, the Galaxy Watch 5 Pro's own resolution.
     Theme colours: 0 orange, 1 lilac, 2 periwinkle, 3 tan, 4 rust. -->
<WatchFace width="450" height="450" clipShape="CIRCLE">
  <Metadata key="CLOCK_TYPE" value="DIGITAL"/>
  <Metadata key="PREVIEW_TIME" value="10:08:32"/>
  <UserConfigurations>
    <ColorConfiguration id="themeColor" displayName="@string/theme_label" defaultValue="tng">''')
for n,_,c in themes:o.append(f'      <ColorOption id="{n}" displayName="@string/theme_{n}" colors="{" ".join(c)}"/>')
o.append('''    </ColorConfiguration>
  </UserConfigurations>
  <Scene backgroundColor="#FF000000">''')
group("interactive",0,0,450,450,interactive,HIDE)
sect("Active time: no built-in source exists, so this row reads Samsung Health's Daily Activity; changeable on the watch")
slot(0,104,146,"slot_active","EMPTY",active,lambda:active(None),''.join(f' {k}Provider="{DAILY}" {k}ProviderType="{t}"' for k,t in(("primary","SHORT_TEXT"),("secondary","RANGED_VALUE"))))
sect("Always-on display: thin, dim outlines to save power and avoid burn-in")
group("ambient",0,0,450,450,ambient,SHOW,alpha=0)
o.append("  </Scene>\n</WatchFace>")
OUT=pathlib.Path(__file__).parent.parent/'watchface/src/main/res/raw/watchface.xml'
OUT.write_text("\n".join(o)+"\n")
