from flask import Flask, render_template, request, redirect, url_for, send_file, session, jsonify
import os
from werkzeug.utils import secure_filename
import pandas as pd
from data_processing import SAPDataProcessor
from visualizations import create_sales_over_time_chart, create_top_products_chart, create_regional_distribution_chart
import secrets

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', secrets.token_hex(16))

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    session.clear()
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(url_for('index'))
    
    file = request.files['file']
    
    if file.filename == '':
        return redirect(url_for('index'))
    
    if file and file.filename and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        processor = SAPDataProcessor(filepath)
        
        success, message = processor.read_csv()
        if not success:
            return render_template('index.html', error=message)
        
        success, message = processor.validate_columns()
        if not success:
            return render_template('index.html', error=message)
        
        success, message = processor.clean_data()
        if not success:
            return render_template('index.html', error=message)
        
        session['filepath'] = filepath
        session['filename'] = filename
        
        return redirect(url_for('analyze'))
    
    return render_template('index.html', error='Invalid file format. Please upload a CSV file.')

@app.route('/analyze')
def analyze():
    filepath = session.get('filepath')
    filename = session.get('filename')
    
    if not filepath or not os.path.exists(filepath):
        return redirect(url_for('index'))
    
    processor = SAPDataProcessor(filepath)
    processor.read_csv()
    processor.clean_data()
    
    region = request.args.get('region', 'All')
    sales_org = request.args.get('sales_org', 'All')
    customer = request.args.get('customer', 'All')
    material = request.args.get('material', 'All')
    start_date = request.args.get('start_date', '')
    end_date = request.args.get('end_date', '')
    
    filtered_df = processor.apply_filters(
        region=region,
        sales_org=sales_org,
        customer=customer,
        material=material,
        start_date=start_date if start_date else None,
        end_date=end_date if end_date else None
    )
    
    kpis = processor.get_kpis(filtered_df)
    filter_options = processor.get_filter_options()
    
    sales_over_time = processor.get_sales_over_time(filtered_df)
    top_products = processor.get_top_products(filtered_df, top_n=5)
    regional_distribution = processor.get_regional_distribution(filtered_df)
    
    chart1 = create_sales_over_time_chart(sales_over_time)
    chart2 = create_top_products_chart(top_products)
    chart3 = create_regional_distribution_chart(regional_distribution)
    
    session['filter_params'] = {
        'region': region,
        'sales_org': sales_org,
        'customer': customer,
        'material': material,
        'start_date': start_date,
        'end_date': end_date
    }
    
    return render_template('dashboard.html',
                         filename=filename,
                         kpis=kpis,
                         filter_options=filter_options,
                         selected_filters={
                             'region': region,
                             'sales_org': sales_org,
                             'customer': customer,
                             'material': material,
                             'start_date': start_date,
                             'end_date': end_date
                         },
                         chart1=chart1,
                         chart2=chart2,
                         chart3=chart3,
                         record_count=len(filtered_df))

@app.route('/download')
def download():
    filepath = session.get('filepath')
    filter_params = session.get('filter_params')
    
    if not filepath or not os.path.exists(filepath) or not filter_params:
        return redirect(url_for('index'))
    
    processor = SAPDataProcessor(filepath)
    processor.read_csv()
    processor.clean_data()
    
    filtered_df = processor.apply_filters(
        region=filter_params.get('region'),
        sales_org=filter_params.get('sales_org'),
        customer=filter_params.get('customer'),
        material=filter_params.get('material'),
        start_date=filter_params.get('start_date') if filter_params.get('start_date') else None,
        end_date=filter_params.get('end_date') if filter_params.get('end_date') else None
    )
    
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], 'filtered_results.csv')
    filtered_df.to_csv(output_path, index=False)
    
    return send_file(output_path, as_attachment=True, download_name='sap_filtered_results.csv')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
