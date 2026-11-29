import gc,json,socket,ssl,threading
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

Window.clearcolor=(0,0,0,1)
Y,R,G,C,B,M,S="FFFF55","FF5555","55FF55","55FFFF","5555FF","FF55FF","888888"

SRV={
    "1":("Comss.one DNS",C,"dns.comss.one","83.220.169.155"),
    "2":("Quad9",B,"dns.quad9.net","9.9.9.9"),
    "3":("Xbox DNS",G,"xbox-dns.ru","111.88.96.50"),
    "4":("Control D",M,"://controld.com","76.76.2.0")
}

Q=b"\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00\x07example\x03com\x00\x00\x01\x00\x01"
CTX=ssl.create_default_context();CTX.check_hostname=False;CTX.verify_mode=ssl.CERT_NONE

class FlashlightDNSApp(App):
    def build(self):
        self.started=False
        self.run_proxy=False
        self.sock=None
        
        root=BoxLayout(orientation="vertical",padding=25,spacing=15)
        self.scroll=ScrollView(size_hint=(1,0.88),do_scroll_x=False)
        
        self.out=Label(
            text=f"[color={Y}]Flashlight[/color][color={R}]DNS[/color] [color={S}]1.0.0[/color]\nType [color={G}]start[/color] to launch...",
            markup=True,
            size_hint_y=None,
            halign="left",
            valign="top",
            font_size="16sp"
        )
        self.scroll.bind(width=self._on_w)
        self.out.bind(texture_size=self._on_sz)
        
        self.scroll.add_widget(self.out)
        
        self.inp=TextInput(
            hint_text="Type 'start'...",
            multiline=False,
            size_hint=(1,0.12),
            font_size="18sp",
            background_color=(0.15,0.15,0.15,1),
            foreground_color=(1,1,1,1),
            cursor_color=(1,1,0,1)
        )
        self.inp.bind(on_text_validate=self.on_enter)
        
        root.add_widget(self.scroll)
        root.add_widget(self.inp)
        return root

    def _on_w(self,inst,w):
        self.out.text_size=(w,None)

    def _on_sz(self,inst,sz):
        _,h=sz
        self.out.height=h

    def log(self,msg):
        Clock.schedule_once(self._make_cb(msg))

    def _make_cb(self,msg):
        def cb(dt):
            self.out.text+=msg+"\n"
            self.scroll.scroll_y=0
        return cb

    def net_info(self):
        i={"w":"N/A (Android restricted)","t":"Offline","p":"Unknown","c":"Unknown","r":"Unknown","ct":"Unknown","l":"127.0.0.1","pu":"Unavailable","v4":"Unavailable","v6":"Not supported","co":"Unknown"}
        try:
            s=socket.socket(2,2);s.connect(("77.88.8.8",80))
            lip,_=s.getsockname()
            s.close();i["l"]=lip
            if lip.startswith(("192.168.","172.")):i["t"]="Wi-Fi / LAN"
            else:i["t"]="Mobile Data";i["w"]="None (Mobile Network)"
        except:return i
        try:
            s=socket.socket(2,1);s.settimeout(10);s.connect(("ipwho.is",80))
            s.sendall(b"GET / HTTP/1.1\r\nHost: ipwho.is\r\nUser-Agent: curl/8.0\r\nConnection: close\r\n\r\n")
            chunks=[]
            while 1:
                c=s.recv(4096)
                if not c:break
                chunks.append(c)
            s.close()
            raw=b"".join(chunks)
            _,body=raw.split(b"\r\n\r\n",1)
            t=body.decode("utf-8","ignore")
            d=json.loads(t[t.find("{"):t.rfind("}")+1])
            if d.get("success"):
                p=d.get("ip","Unknown");i.update({"pu":p,"v4":p if "." in p else "Unavailable","p":d.get("connection",{}).get("isp","Unknown"),"c":d.get("country","Unknown"),"r":d.get("region","Unknown"),"ct":d.get("city","Unknown"),"co":f"{d.get('latitude','?')}, {d.get('longitude','?')}"})
        except:pass
        return i

    def show_menu(self):
        self.log(f"\nWelcome to [color={Y}]Flashlight[/color][color={R}]DNS[/color] [color={S}]1.0.0[/color]\ncreated by [color={C}]LASER Software[/color]\n[color={S}]Gathering network info...[/color]")
        n=self.net_info();gc.collect()
        info_txt=(
            f"[color={S}]--- Network Info ---[/color]\n"
            f"Wi-Fi name: [color={C}]{n['w']}[/color]\n"
            f"Connection type: [color={Y}]{n['t']}[/color]\n"
            f"Provider: [color={G}]{n['p']}[/color]\n"
            f"Country: {n['c']} | Region: {n['r']}\n"
            f"City: {n['ct']}\n"
            f"Local IP address: [color={S}]{n['l']}[/color]\n"
            f"Public IP address: [color={C}]{n['pu']}[/color]\n"
            f"IPv4: {n['v4']}\n"
            f"IPv6: [color={S}]{n['v6']}[/color]\n"
            f"Coordinates user: [color={M}]{n['co']}[/color]\n"
            f"[color={S}]--------------------[/color]\n\nChoose a connection:"
        )
        self.log(info_txt)
        for k,(nm,cl,_,_) in SRV.items():
            self.log(f"([color=FFFFFF]{k}[/color]) — [color={cl}]{nm}[/color]")
        self.log(f"([color=FFFFFF]0[/color]) — [color={R}]Turn off DNS[/color]")

    def q_dns(self,h,ip,d):
        try:
            r=socket.socket(2,1);r.settimeout(20);t=CTX.wrap_socket(r,server_hostname=h);t.connect((ip,853))
            t.sendall(len(d).to_bytes(2,"big")+d);a=t.recv(int.from_bytes(t.recv(2),"big"));t.close()
            if a:return a
        except:pass
        u=socket.socket(2,2);u.settimeout(20)
        try:
            u.sendto(d,(ip,53))
            res,_=u.recvfrom(512)
            return res
        finally:u.close()

    def worker(self,h,ip):
        while self.run_proxy:
            try:
                d,a=self.sock.recvfrom(512)
                if not self.run_proxy:break
                r=self.q_dns(h,ip,d)
                if r:self.sock.sendto(r,a)
            except:pass

    def on_enter(self,instance):
        c=instance.text.strip()
        instance.text=""
        if not c:return
        self.log(f"\n> {c}")
        threading.Thread(target=self.process_cmd,args=(c,),daemon=True).start()

    def _set_hint(self,txt):
        def cb(dt):self.inp.hint_text=txt
        Clock.schedule_once(cb)

    def process_cmd(self,c):
        if not self.started:
            if c.lower()=="start":
                self.started=True
                self._set_hint("Enter 1-4 or 0...")
                self.show_menu()
            else:
                self.log(f"[color={R}]Type 'start' first![/color]")
            return

        if c=="0":
            if self.run_proxy:
                self.run_proxy=False
                if self.sock:self.sock.close()
                gc.collect()
                self.log(f"[color={Y}]DNS disabled.[/color]")
                self.show_menu()
            else:
                self.log(f"[color={S}]DNS is already off.[/color]")
            return
        if c not in SRV:
            self.log(f"[color={R}]Enter 1-4 (or 0 to disable)[/color]")
            return
        if self.run_proxy:
            self.log(f"[color={Y}]Turn off current DNS first (enter 0)[/color]")
            return
        nm,cl,h,ip=SRV[c]
        self.log(f"[color={Y}]loading[/color]")
        try:
            self.q_dns(h,ip,Q)
        except Exception as e:
            code=getattr(e,"errno",None) or type(e).__name__
            self.log(f"[color={R}]contact to server failed, error code: ({code}) ({e})[/color]")
            return
        self.sock=socket.socket(2,2);self.sock.settimeout(1.0);pt=10553
        while pt<65535:
            try:self.sock.bind(("127.0.0.1",pt));break
            except:pt+=1
        self.run_proxy=True
        threading.Thread(target=self.worker,args=(h,ip),daemon=True).start()
        gc.collect()
        self.log(f"[color={G}]done (successful contact with server)[/color]\n[color={S}]Running in background on 127.0.0.1:{pt}\nEnter 0 to stop DNS[/color]")

if __name__=="__main__":
    FlashlightDNSApp().run()
