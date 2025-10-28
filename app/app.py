import os
from flask import Flask, render_template
import traceback
import redis




app = Flask(__name__)



r = redis.Redis(host='redis', port=6379, decode_responses=True)


@app.route('/')

 
def home():
    return render_template('index.html')
   
@app.route('/count')
def count():
    
     visit_number = r.incr('visit_count')

   
     return f"You are visitor number: {visit_number}"
   

    
   
  
      
 
  
 

   


if  __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)