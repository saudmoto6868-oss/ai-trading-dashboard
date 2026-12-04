# تشغيل مسجّل الفوت برينت مجانًا (Oracle Cloud Always Free)

**ليه ده:** المسجّل لازم يفضل شغال 24 ساعة ويكون ليه قرص دايم.
- Oracle Always Free بيدي سيرفر صغير مجاني للأبد و10 تيرا ترافيك في الشهر.
- Google المجاني ترافيكه 1 جيجا بس، وده ممكن يدفّعك فلوس.
- Render المجاني بينام بعد 15 دقيقة.

**المدة:** حوالي 30 دقيقة.

**محتاج:**
- كارت بنكي للتحقق بس. Oracle بتحجز مبلغ صغير وبترجعه، ومفيش أي خصم طول ما إنت على Always Free.
- حساب GitHub علشان DuckDNS.

## 1) اسم مجاني للسيرفر (DuckDNS) - دقيقتين
1. ادخل duckdns.org، واعمل Sign in بحساب GitHub.
2. اكتب اسم في خانة sub domain (مثلًا `six8fp`) ودوس **add domain**.
3. انسخ الـ **token** اللي ظاهر فوق في الصفحة. ده سر، ماتبعتهوش في الشات.

## 2) حساب Oracle والسيرفر - 15 دقيقة
1. ادخل oracle.com/cloud/free ودوس **Start for free**.
2. في **Home Region** اختار **Germany Central (Frankfurt)**.
   - ماتختارش أمريكا، لأن OKX ممكن يمنع السيرفرات الأمريكي.
   - المنطقة دي مابتتغيرش بعدين.
3. بعد ما الحساب يتفتح: **Create a VM instance**.
   - **Image:** Ubuntu (22.04 أو 24.04).
   - **Shape:** VM.Standard.E2.1.Micro (مكتوب جنبه Always Free-eligible).
   - **Add SSH keys:** اختار Generate a key pair for me، ونزّل المفتاحين واحتفظ بيهم.
   - دوس **Create**، واستنى لحد ما الحالة تبقى Running، وانسخ **Public IP address**.
4. افتح البورتات 80 و443:
   - من صفحة السيرفر: Primary VNIC ← Subnet ← Security Lists ← Default Security List ← **Add Ingress Rules**.
   - Source CIDR: `0.0.0.0/0`.
   - Destination Port Range: `80,443`.
   - Save.

## 3) شغّل السكريبت - 5 دقايق
- **أسهل طريقة:** من صفحة السيرفر دوس **Cloud Shell** (فوق يمين)، أو استخدم أي برنامج SSH بالمفتاح اللي نزّلته.
- اتصل بالسيرفر: `ssh -i <المفتاح> ubuntu@<Public IP>`.
- بعدين الصق السطرين دول، وبدّل الاسم والتوكن:
```
curl -fsSL https://raw.githubusercontent.com/saudmoto6868-oss/ai-trading-dashboard/main/recorder/setup_vm.sh -o setup_vm.sh
bash setup_vm.sh six8fp.duckdns.org <DuckDNS-token>
```
- في الآخر هيكتب:
```
DONE. In Streamlit Secrets put:   FOOTPRINT_SERVER_URL = "https://six8fp.duckdns.org"
```

**ملحوظة:** السكريبت بينزل من فرع main. يعني لازم الـ PR #273 يكون اتدمج الأول، أو بدّل `main` في الرابط بـ `ccr-75770d85-hmbln9`.

## 4) اربط التطبيق - دقيقة
- Streamlit Cloud ← التطبيق ← Settings ← Secrets.
- ضيف السطر ده:
```
FOOTPRINT_SERVER_URL = "https://six8fp.duckdns.org"
```
- احفظ. التطبيق هيعيد التشغيل لوحده.

## هتعرف إنه شغال إزاي
- افتح `https://<اسمك>.duckdns.org/health` في المتصفح.
  - لازم يظهر `"ok": true` واسم الرموز.
- على الشارت، الملاحظة اللي تحت الفوت برينت هتختفي.
  - بعد ساعات من التشغيل، الشموع القديمة هيبقى فيها بيانات لكل سعر.
  - بيحتفظ بـ 7 أيام.
  - التاريخ بيبدأ من لحظة التشغيل. مفيش حد يقدر يرجّع اللي فات قبل كده.

## لو حاجة مااشتغلتش
- **"DuckDNS said no":** الاسم أو التوكن غلط.
- **"https ... not reachable yet":** البورتات 80 و443 مش مفتوحة في الخطوة 2.4. افتحها، واستنى دقيقة، وبعدين نفّذ `sudo systemctl restart caddy`.
- **حالة المسجّل:** `sudo systemctl status fp-recorder`.
- **السجل:** `sudo journalctl -u fp-recorder -n 50`.
- **تغيير الرموز:** شغّل السكريبت تاني وحط الرموز في الآخر:
```
bash setup_vm.sh six8fp.duckdns.org <token> BTC-USDT,ETH-USDT,SOL-USDT
```

**اللي ماتجربش:** السكريبت اتفحص كتابيًا بس. ماتشغلش على سيرفر حقيقي من هنا، لأن الـ sandbox مالوش وصول لـ Oracle ولا OKX. لو وقف عند خطوة، ابعتلي آخر 20 سطر طلعوا.
