# -*- coding: UTF-8 -*-


# -------------------------------------------------
# v0.2

# v0.2 20230425
# 为gpttogether提供服务的基础功能
# .nin

# v0.1

# v0.1 20230425
# 为slackbot和gptgate提供服务的函数
# .nin
# -------------------------------------------------





from flask import Flask, render_template, flash, request, jsonify,redirect,abort
#from slackeventsapi import SlackEventAdapter
import time
import requests
from datetime import datetime, timedelta
from flask_cors import CORS
from simplelog import logger
from views_avatar import *

app = Flask(__name__)

# --------------------------------
app.add_url_rule("/avatar/avatar_requirevoice", view_func=avatar_requireVoice, methods=['GET', 'POST'])
app.add_url_rule("/avatar/avatar_talk2AI", view_func=avatar_talk2AI, methods=['GET', 'POST'])
app.add_url_rule("/avatar/avatar_clearchathistory", view_func=avatar_ClearHistory, methods=['GET', 'POST'])
app.add_url_rule("/avatar/avatar_fetchchathistory", view_func=avatar_fetchHistory, methods=['GET', 'POST'])


@app.route("/", methods=['GET', 'POST'])
def index():
    # return render_template('avatar.html')
    return("success")

CORS(app, resources=r'/*')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5052,debug=True)
    