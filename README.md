# Python Learning Repo — Beginner to Advanced

Har topic apni ek alag `.py` file me hai. File kholo, comments padho, aur run karke output dekho.
Sabse simple way: file ko VS Code me kholo, Run button dabao (ya terminal me `python filename.py`).

## Kaise seekhna hai

1. Folders ko number ke order me follow karo: `01_basics` → `02_intermediate` → `03_advanced` → `04_data_science_intro` → `05_projects` → `06_interview_prep`
2. Har folder ke andar files bhi number order me hain — usi order me padho.
3. Har file khud se run hoti hai (`if __name__ == "__main__":` block hai) — bina kisi setup ke output dikhega (jaha extra library chahiye hogi, file ke top comment me likha hoga).
4. Ek file achhe se samajh aa jaye to usme thoda change karke khud experiment karo — yahi sabse best tarika hai seekhne ka.

## Setup (ek baar)

```powershell
# Python installed hai check karo
python --version

# (Recommended) virtual environment banao is repo ke andar
python -m venv venv
venv\Scripts\activate

# 04_data_science_intro aur kuch 05_projects files ke liye extra libraries chahiye
pip install -r requirements.txt
```

## Folder Structure

```
python-learning-repo/
  01_basics/              -> Python syntax ki nींव: variables, loops, functions, data types
  02_intermediate/        -> OOP, generators, decorators, file/JSON/regex handling
  03_advanced/            -> Concurrency, type hints, design patterns, testing, DB, APIs
  04_data_science_intro/  -> NumPy, Pandas, Matplotlib basics (pip install zaroori)
  05_projects/            -> Chhote real projects jo upar ke concepts use karte hain
  06_interview_prep/      -> DSA patterns jo Python me commonly poochhe jaate hain
```

## Progress Tips

- Roz 2-3 files padho aur run karo — consistency zyada zaroori hai speed se.
- Jo file samajh na aaye, usko dobara padho ya code ko print statements daal ke experiment karo.
- `05_projects` tak pahunchne se pehle `01_basics` aur `02_intermediate` solid hone chahiye.
- `10_chatbot_with_llm_api.py` (05_projects) ke liye ek API key chahiye hogi (Claude/OpenAI) — file ke comments me instructions hain.

Happy coding!
