from flask import Flask, render_template, request
import requests

# Flaskアプリケーションを初期化
app = Flask(__name__)

# あなたのAPIキーをここに設定してください
API_KEY = "693ffd768091912850408328"
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/"

def get_exchange_rates(base_currency):
    """
    APIから為替レートを取得する関数（前回のコードを少し変更）
    """
    try:
        response = requests.get(BASE_URL + base_currency)
        data = response.json()
        if data.get("result") == "success":
            return data["conversion_rates"]
        else:
            return None # エラーの場合はNoneを返す
    except Exception as e:
        print(e)
        return None

# --- ここからがWebページに関する設定 ---

# 1. トップページを表示するためのルート
@app.route('/')
def index():
    """
    ユーザーが最初にアクセスしたときに、入力フォームのあるHTMLページを表示する
    """
    return render_template('index.html')

# 2. 換算処理を行い、結果を表示するためのルート
@app.route('/convert', methods=['POST'])
def convert():
    """
    入力フォームから送られてきたデータを受け取って、換算処理を行う
    """
    # フォームからデータを取得
    amount = float(request.form.get('amount'))
    from_currency = request.form.get('from_currency')
    to_currency = request.form.get('to_currency')

    # レートを取得
    rates = get_exchange_rates(from_currency)

    result_text = ""
    if rates:
        rate = rates.get(to_currency)
        if rate:
            converted_amount = amount * rate
            result_text = f"{amount:,.2f} {from_currency} は {converted_amount:,.2f} {to_currency} です。"
        else:
            result_text = "通貨のレートが見つかりませんでした。"
    else:
        result_text = "APIからレートを取得できませんでした。APIキーが正しいか確認してください。"

    # 計算結果を同じHTMLページに渡して表示する
    return render_template('index.html', result=result_text)

# --- 実行のための設定 ---
if __name__ == '__main__':
    app.run(debug=True)