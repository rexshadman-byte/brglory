# REX BR GLORY — Railway Deployment

## 1) GitHub-এ আপলোড
1. ZIP extract করো।
2. Extract করা সব ফাইল/ফোল্ডার একটি নতুন GitHub repository-র root-এ upload করো।
3. `rex_glory.py`, `railway_start.py`, `requirements.txt`, `Procfile`, `templates/` এবং `assets/` যেন repository root-এ থাকে।

## 2) Railway deploy
1. Railway Dashboard → **New Project** → **Deploy from GitHub Repo**।
2. তোমার repository select করো।
3. Service → **Settings** → **Deploy**-এ Start Command সেট করো: `python railway_start.py`
4. Railway → Service → **Variables**-এ এই দুটো variable যোগ করো:
   - `ADMIN_PASSWORD` = নিজের শক্তিশালী, unique password
   - `DATA_DIR` = `/data`
5. Service → **Settings/Volumes** থেকে একটি Volume attach করে mount path `/data` দাও।
6. Deploy করো। Railpack `requirements.txt` থেকে Python dependencies install করবে।
7. Service → **Settings → Networking** থেকে **Generate Domain** চাপো।

## 3) Login URL
- Website: `/`
- User dashboard: `/dashboard`
- Admin panel: `/admin-panel`
- Admin username: `admin`
- Admin password: Railway Variables-এ দেওয়া `ADMIN_PASSWORD`।

## গুরুত্বপূর্ণ
- এটি web app চালু করে; terminal-এর interactive setup wizard চালায় না।
- মূল ZIP-এ থাকা token cache, device data, account JSON এবং runtime cache নিরাপত্তার জন্য বাদ দেওয়া হয়েছে। অ্যাপ `/data`-তে নতুন runtime data তৈরি করবে।
- `/data`-তে Railway Volume attach না করলে redeploy/restart-এ runtime data হারাতে পারে।
- মূল ZIP-এ থাকা credentials/tokens প্রকাশিত হয়ে থাকলে সেগুলো পরিবর্তন করো।
- `ADMIN_PASSWORD` না দিলে app ইচ্ছাকৃতভাবে start হবে না।
- Railway HTTPS session cookies enabled.
- Python syntax check করা হয়েছে; Railway-তে live deploy test করা হয়নি।
