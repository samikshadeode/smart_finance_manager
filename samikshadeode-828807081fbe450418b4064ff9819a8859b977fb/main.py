import os
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
from datetime import datetime
from datetime import timedelta



from helpers import apology, login_required

app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

db = SQL("sqlite:///data.db")

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

total_balance=0

@app.route("/",methods=['GET','POST'])
def index():
    return render_template("index.html")



@app.route("/register",methods=['GET','POST'])
def register():
    if request.method=="GET":
        return render_template("register.html")

    elif request.method=="POST":
       password=request.form.get("password")
       username=request.form.get("username")
       confirm_password=request.form.get("confirmation")

       rows=db.execute("SELECT username FROM users WHERE username=?",username)
       if len(rows)==1:
           return apology("Username is already taken!")

       if not password:
           return apology("Password is necesssary",400)

       if not username:
           return apology("Username is necessary",400)

       if not confirm_password:
           return apology("Confirmaton of password is necessary",400)

       if confirm_password!=password:
           return apology("Password does not match")

       password_hash=generate_password_hash(password)

       try:
           user=db.execute("INSERT INTO users (username,hash) VALUES(?,?)",username,password_hash)

       except ValueError:
           return apology("Username already taken!")

       return redirect("/")




@app.route("/login",methods=["GET","POST"])
def login():
    if request.method == "POST":
        if not request.form.get("username"):
            return apology("must provide username", 403)

        elif not request.form.get("password"):
            return apology("must provide password", 403)


        rows=db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))


        if len(rows) != 1 or not check_password_hash( rows[0]["hash"], request.form.get("password")):
            return apology("invalid username and/or password", 403)

        session["user_id"] = rows[0]["id"]
        return redirect("/")

    elif request.method=="GET":
        return render_template("login.html")






@app.route("/records", methods=["GET", "POST"])
@login_required
def add_records():
    if request.method == "GET":
        return render_template("records.html")

    elif request.method == "POST":

        if request.form.get("income"):

            income = float(request.form.get("income"))
            income_category = request.form.get("income_categories")
            if not income_category:
                return apology("Choose a category")
            user_id = session["user_id"]

            rows5 = db.execute("SELECT * FROM users WHERE id=?", session["user_id"])
            balance1 = rows5[0]["cash"]

            if (balance1 + income) < 0:
                return apology("Invalid balance")
            else:
                rows1 = db.execute(
                    "INSERT INTO transactions(user_id,type,category,amount,date) VALUES(?,?,?,?,?)",
                    user_id, "income", income_category, income, datetime.now()
                )
                rows3 = db.execute(
                    "UPDATE users SET cash=? WHERE id=?",
                    (balance1 + income), session["user_id"]
                )
                flash("Transaction recorded!")
                return redirect("/")

        elif request.form.get("expense"):

            expense = float(request.form.get("expense"))
            expense_category = request.form.get("expense_categories")
            if not expense_category:
                return apology("Choose a category")
            user_id = session["user_id"]

            rows4 = db.execute("SELECT * FROM users WHERE id=?", session["user_id"])
            balance2 = rows4[0]["cash"]

            if (balance2 - expense) < 0:
                return apology("Invalid balance")
            else:
                rows2 = db.execute(
                    "INSERT INTO transactions(user_id,type,category,amount,date) VALUES(?,?,?,?,?)",
                    user_id, "expense", expense_category, expense, datetime.now()
                )
                rows6 = db.execute(
                    "UPDATE users SET cash=? WHERE id=?",
                    (balance2 - expense), session["user_id"]
                )
                flash("Transaction recorded!")
                return redirect("/")

        else:
            return apology("Submit either income or expense")

@app.route("/search_transaction",methods=['GET','POST'])
@login_required
def search_transactions():
   if request.method=="GET":
       return render_template("search_transactions.html")


   elif request.method=="POST":
       date=request.form.get("search_date")
       transactions=db.execute("SELECT * FROM transactions WHERE user_id=? AND date=?",session["user_id"],date)
       if not date:
           return apology("Enter a valid date!")


       return render_template("show_search_transactions.html",transactions=transactions)


@app.route("/calculate_between_2_dates",methods=["GET","POST"])
@login_required
def calculate_between_2_dates():
    if request.method=="GET":
        return render_template("calculate_between_2_dates.html")
    elif request.method=="POST":
        start_date=request.form.get("start_date")
        end_date=request.form.get("end_date")

        if not start_date:
            return apology("Enter a valid start date")
        if not end_date:
            return apology("Enter a valid end date")

        transactions=db.execute("SELECT * FROM transactions WHERE user_id=? AND date>=? AND date<=?",session["user_id"],start_date,end_date)
        return render_template("show_between_2_dates.html",transactions=transactions)



@app.route("/spike_detection",methods=["GET","POST"])
@login_required
def spike_detection():
    date1=datetime.now()-timedelta(days=7)
    date2=datetime.now()-timedelta(days=14)
    weeks=db.execute("SELECT SUM(amount) AS total FROM transactions WHERE date>=? AND date<=? and user_id=? AND type=?",date1,datetime.now(),session["user_id"],"expense")
    sum1=weeks[0]["total"] or 0
    weeks2=db.execute("SELECT SUM(amount) AS total FROM transactions AS total WHERE date>=? AND date<=? AND user_id=? AND type=?",date2,date1,session["user_id"],"expense")
    sum2=weeks2[0]["total"] or 0


    return render_template("spike.html",sum1=sum1,sum2=sum2)


@app.route("/set_budgets",methods=["GET","POST"])
def set_budgets():
    if request.method=="GET":
         return render_template("set_budgets.html")
    elif request.method=="POST":
        category=request.form.get("budget_categories")
        if not category:
            return apology("Choose a category")
        amount=request.form.get("budget")
        if not amount:
            return apology("Choose an amount")
        checker=db.execute("SELECT * FROM budgets WHERE category=? AND user_id=?",category,session["user_id"])
        if (len(checker)==0):
             rows=db.execute("INSERT INTO budgets (amount,category,user_id) VALUES(?,?,?)",amount,category,session["user_id"])
        else:
            budgets=db.execute("UPDATE budgets SET amount=? WHERE category=? AND user_id=? ",amount,category,session["user_id"])

        return render_template("set_budgets.html")



@app.route("/optimisation",methods=["GET","POST"])
@login_required
def optimisation():
     budgets1=db.execute("SELECT * FROM budgets WHERE user_id=? AND category=?",session["user_id"],"Stationery")

     budgets2=db.execute("SELECT * FROM budgets WHERE user_id=? AND category=?",session["user_id"],"Recreation")

     budgets3=db.execute("SELECT * FROM budgets WHERE user_id=? AND category=?",session["user_id"],"Tuition")

     budgets4=db.execute("SELECT * FROM budgets WHERE user_id=? AND category=?",session["user_id"],"Grocery")


     limit_s=budgets1[0]["amount"]
     limit_t=budgets3[0]["amount"]
     limit_r=budgets2[0]["amount"]
     limit_g=budgets4[0]["amount"]


     importances=[{"category":"stationery","limit":limit_s,"importance":6},
                  {"category":"tuition","limit":limit_t,"importance":7},
                  {"category":"recreation","limit":limit_r,"importance":5},
                  {"category":"grocery","limit":limit_g,"importance":9}]

     allocations=[]
     remaining_budget=300
     total_imp=0
#later accept from user
     importances.sort(key=lambda x: x["importance"] / (x["limit"]) if x["limit"]!=0 else 0, reverse=True)

     for importance in importances:
                 if importance['limit']<=remaining_budget:
                       total_imp=total_imp+importance['importance']
                       remaining_budget=remaining_budget-importance['limit']
                       temp={"category":importance['category'],"limit":importance['limit']}
                       allocations.append(temp)

                 else:
                       total_imp+=(importance['importance']/importance['limit'])*remaining_budget
                       temp={"category":importance['category'],"limit":remaining_budget}
                       allocations.append(temp)
                       remaining_budget=0
                       break

     return render_template("optimisation.html",allocations=allocations)




@app.route("/goals",methods=["GET","POST"])
@login_required
def add_goals():
    if request.method=="GET":
        return render_template("add_goals.html")
    elif request.method=="POST":
        goal=request.form.get("goal")
        target=request.form.get("date")
        amount=request.form.get("amount")

        if not goal:
            return apology("Enter a goal")
        if not target:
            return apology("Enter target date")
        if not amount:
            return apology("Enter amount")

        rows=db.execute("INSERT INTO goals(purpose,amount,target_date,user_id) VALUES(?,?,?,?)",goal,amount,target,session["user_id"])

        flash("Goal recorded!")
        return redirect("/")


@app.route("/add_savings",methods=["GET","POST"])
@login_required
def add_savings():
    if request.method=="GET":
        goals=db.execute("SELECT purpose FROM goals WHERE user_id=?",session["user_id"])
        return render_template("add_savings.html",goals=goals)
    elif request.method=="POST":
        savings=request.form.get("savings")
        purpose=request.form.get("purpose")
        rows=db.execute("UPDATE goals SET saved_amount=? WHERE purpose=?",savings,purpose)

        if not savings:
            return apology("Invalid savings!")
        if not purpose:
            return apology("Enter savings purpose")


        return redirect("/")

@app.route("/view_progress",methods=["GET","POST"])
@login_required
def statistics():
    #pie chart and graphs
    progresses=[]
    goals=db.execute("SELECT * FROM goals WHERE user_id=?",session["user_id"])
    for goal in goals:
        progress_percentage=(goal['saved_amount']/goal['amount'])*100
        temp={"purpose":goal['purpose'],"amount":goal["amount"],"progress_percentage":progress_percentage}
        progresses.append(temp)

    return render_template("view_progress.html",progresses=progresses)



@app.route("/recurring_pattern",methods=["GET","POST"])
@login_required
def recurring_pattern():

      recurrings=[]
      frequency_map={}


      trial=db.execute("INSERT INTO transactions(user_id,type,category,amount,date) VALUES(?,?,?,?,?)",session["user_id"],"expense","Recreations",500,  datetime(2026, 6, 1, 18, 45, 30))
      trial2=db.execute("INSERT INTO transactions(user_id,type,category,amount,date) VALUES(?,?,?,?,?)",session["user_id"],"expense","Recreations",500,  datetime(2026, 7, 1, 18, 45, 30))
      trial3=db.execute("INSERT INTO transactions(user_id,type,category,amount,date) VALUES(?,?,?,?,?)",session["user_id"],"expense","Recreations",500,  datetime(2026, 8, 1, 18, 45, 30))


      rows=db.execute("SELECT * FROM transactions WHERE user_id=? ORDER BY category,amount,date",session["user_id"])

      for i in range(0,len(rows)):
                  temp=(rows[i]["category"],rows[i]["amount"],datetime.fromisoformat(rows[i]["date"]).day)
                  if temp in frequency_map:
                      frequency_map[temp]+=1
                  else:
                      frequency_map[temp]=1


      for pattern,count in frequency_map.items():
           if count>=3:
               category, amount, day = pattern
               temp={"category":category,"amount":amount,"day":day}
               recurrings.append(temp)

      print(recurrings)

      return render_template("recurring.html",recurrings=recurrings)




@app.route("/max_profit_streak",methods=["GET","POST"])
@login_required
def max_profit_streak():
    streak_start_day=datetime.now().date()
    net_flow=[]
    rows=db.execute("SELECT * FROM transactions WHERE user_id=?",session["user_id"])
    for i in range(0,len(rows)):
        if rows[i]["type"]=="expense":
            temp={"amount":-rows[i]["amount"],"date":datetime.fromisoformat(rows[i]["date"]).date()}
            net_flow.append(temp)
        elif rows[i]["type"]=="income":
            temp={"amount":rows[i]["amount"],"date":datetime.fromisoformat(rows[i]["date"]).date()}
            net_flow.append(temp)

    curr_sum=0
    max_sum=0
    for n in net_flow:
          curr_sum=curr_sum+n["amount"]
          if curr_sum>max_sum:
              max_sum=curr_sum
              streak_end_day=n["date"]

          if curr_sum<0:
              curr_sum=0
              streak_start_day=n["date"]

    total_streak_days=(streak_end_day-streak_start_day).days+1
    return render_template("most_profit.html",streak_end_day=streak_end_day,streak_start_day=streak_start_day,total_streak_days=total_streak_days)



@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/show_all_transactions")
def show_all_transactions():
    rows=db.execute("SELECT * FROM transactions WHERE user_id=?",session["user_id"])
    return render_template("show_all_transactions.html",rows=rows)


if __name__ == "__main__":
    app.run(debug=True,port=5000)

