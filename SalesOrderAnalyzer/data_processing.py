import pandas as pd
import numpy as np
from datetime import datetime

class SAPDataProcessor:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.cleaned_df = None
        
    def read_csv(self):
        try:
            self.df = pd.read_csv(self.filepath)
            return True, "File loaded successfully"
        except Exception as e:
            return False, f"Error reading file: {str(e)}"
    
    def validate_columns(self):
        required_columns = ['SalesOrderID', 'CustomerName', 'Material', 'Region', 
                          'SalesOrganization', 'OrderDate', 'NetValue']
        missing_columns = [col for col in required_columns if col not in self.df.columns]
        
        if missing_columns:
            return False, f"Missing required columns: {', '.join(missing_columns)}"
        return True, "All required columns present"
    
    def clean_data(self):
        df = self.df.copy()
        
        df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
        
        if 'DeliveryDate' in df.columns:
            df['DeliveryDate'] = pd.to_datetime(df['DeliveryDate'], errors='coerce')
        
        df['NetValue'] = pd.to_numeric(df['NetValue'], errors='coerce')
        df['OrderQuantity'] = pd.to_numeric(df.get('OrderQuantity', 0), errors='coerce')
        
        df = df.dropna(subset=['SalesOrderID', 'CustomerName', 'NetValue', 'OrderDate'])
        
        df = df[df['NetValue'] > 0]
        
        df = df.sort_values('OrderDate')
        
        self.cleaned_df = df
        return True, f"Data cleaned. {len(df)} valid records."
    
    def get_kpis(self, filtered_df=None):
        df = filtered_df if filtered_df is not None else self.cleaned_df
        
        if df is None or len(df) == 0:
            return {
                'total_orders': 0,
                'total_revenue': 0,
                'average_order_value': 0,
                'top_customers': [],
                'most_sold_product': 'N/A',
                'date_range': 'N/A'
            }
        
        total_orders = len(df)
        total_revenue = df['NetValue'].sum()
        average_order_value = df['NetValue'].mean()
        
        top_customers = df.groupby('CustomerName')['NetValue'].sum().sort_values(ascending=False).head(5)
        
        if 'Material' in df.columns:
            material_sales = df.groupby('Material')['NetValue'].sum()
            most_sold_product = material_sales.idxmax() if len(material_sales) > 0 else 'N/A'
        else:
            most_sold_product = 'N/A'
        
        date_range = f"{df['OrderDate'].min().strftime('%Y-%m-%d')} to {df['OrderDate'].max().strftime('%Y-%m-%d')}"
        
        return {
            'total_orders': total_orders,
            'total_revenue': round(total_revenue, 2),
            'average_order_value': round(average_order_value, 2),
            'top_customers': top_customers.to_dict(),
            'most_sold_product': most_sold_product,
            'date_range': date_range
        }
    
    def apply_filters(self, region=None, sales_org=None, customer=None, 
                     material=None, start_date=None, end_date=None):
        df = self.cleaned_df.copy()
        
        if region and region != 'All':
            df = df[df['Region'] == region]
        
        if sales_org and sales_org != 'All':
            df = df[df['SalesOrganization'] == sales_org]
        
        if customer and customer != 'All':
            df = df[df['CustomerName'] == customer]
        
        if material and material != 'All':
            df = df[df['Material'] == material]
        
        if start_date:
            start = pd.to_datetime(start_date)
            df = df[df['OrderDate'] >= start]
        
        if end_date:
            end = pd.to_datetime(end_date)
            df = df[df['OrderDate'] <= end]
        
        return df
    
    def get_filter_options(self):
        if self.cleaned_df is None:
            return {}
        
        return {
            'regions': sorted(self.cleaned_df['Region'].dropna().unique().tolist()),
            'sales_orgs': sorted(self.cleaned_df['SalesOrganization'].dropna().unique().tolist()),
            'customers': sorted(self.cleaned_df['CustomerName'].dropna().unique().tolist()),
            'materials': sorted(self.cleaned_df['Material'].dropna().unique().tolist()) if 'Material' in self.cleaned_df.columns else [],
            'min_date': self.cleaned_df['OrderDate'].min().strftime('%Y-%m-%d'),
            'max_date': self.cleaned_df['OrderDate'].max().strftime('%Y-%m-%d')
        }
    
    def get_sales_over_time(self, filtered_df=None):
        df = filtered_df if filtered_df is not None else self.cleaned_df
        
        if df is None or len(df) == 0:
            return pd.DataFrame()
        
        df['YearMonth'] = df['OrderDate'].dt.to_period('M')
        sales_over_time = df.groupby('YearMonth')['NetValue'].sum().reset_index()
        sales_over_time['YearMonth'] = sales_over_time['YearMonth'].astype(str)
        
        return sales_over_time
    
    def get_top_products(self, filtered_df=None, top_n=5):
        df = filtered_df if filtered_df is not None else self.cleaned_df
        
        if df is None or len(df) == 0 or 'Material' not in df.columns:
            return pd.DataFrame()
        
        top_products = df.groupby('Material')['NetValue'].sum().sort_values(ascending=False).head(top_n)
        
        return top_products.reset_index()
    
    def get_regional_distribution(self, filtered_df=None):
        df = filtered_df if filtered_df is not None else self.cleaned_df
        
        if df is None or len(df) == 0:
            return pd.DataFrame()
        
        regional_sales = df.groupby('Region')['NetValue'].sum().reset_index()
        
        return regional_sales
