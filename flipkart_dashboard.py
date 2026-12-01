import streamlit as st
import pandas as pd


# PAGE CONFIGURATION


st.set_page_config(
    page_title="Flipkart Product Analytics",
    page_icon="🛒",
    layout="wide"
)



# LOAD PRODUCT DATA

df_products = pd.read_csv("other_products_cleaned.csv")

# Dashboard title
st.title('🛒Flipkart Product Analysis')




# PAGE 1: DASHBOARD


def dashboard():

    st.header('Dashboard')

    st.write("Analyze products, prices, discounts, ratings and sellers.")

    st.subheader("Key Product Metrics")

 # Calculate metrics

    total_products = len(df_products)

    avg_retail_price = df_products["retail_price"].mean()

    avg_discount = df_products["discount_percentage"].mean()

    avg_rating = df_products["rating"].mean()

# Display metrics

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products",total_products)

    col2.metric("Average Retail Price",f"₹{avg_retail_price:,.2f}")

    col3.metric("Average Discount",f"{avg_discount:.2f}%")

    col4.metric("Average Rating",f"{avg_rating:.2f}")


# PRODUCT BY CATEGORY


    st.subheader("Products by Category")
    import matplotlib.pyplot as plt
  
    category_counts = (df_products["category"].value_counts().sort_values(ascending=False))
    fig,ax=plt.subplots(figsize=(5,3))
    ax.bar(category_counts.index,category_counts.values,color='darkblue',width=0.2)
    st.pyplot(fig,use_container_width=False)

import streamlit as st
import mysql.connector
import pandas as pd
 

connection=mysql.connector.connect(
    host='localhost',
    user='root',
    password='Shadow97!root',
    database='flipkart_db')


# PAGE 2: SQL ANALYSIS
def run_sql_query(query):
   cursor = connection.cursor()

   cursor.execute(query)

   result = cursor.fetchall()

   columns = [column[0] for column in cursor.description]

   df = pd.DataFrame(result, columns=columns)

   cursor.close()

   return df

def sql_analysis():
    st.title("SQL Analysis")

    st.write("View business insights from SQL queries.")
    st.write('Explore business insights using SQL queries.')
    st.subheader('Select SQL Analysis')
    with open('flipkart_sql_analysis.sql','r',encoding='utf-8') as file:
       sql_content=file.read()

    sql_queries=[
       query.strip()
       for query in sql_content.split(';')
       if query.strip()][-13:]
    questions=[
       
            "Find the total number of product listings and the average customer rating.",
            "Find the minimum, maximum, and average retail price.",
            "Find the minimum, maximum, and average calculated discount percentage.",
            "Find products with a calculated discount percentage greater than 30%.",
            "Find products with a customer rating of 4.0 or higher.",
            "Find the number of product listings in each category and subcategory.",
            "Find the average calculated discount percentage for each category.",
            "Find categories having more than 100 product listings.",
            "Find brands having more than 10 product listings.",
            "Find the top 10 products with the highest calculated discount percentage.",
            "Compare sellers by average product rating and total customer review count.",
            "Find sellers whose listed products have more than 10,000 customer reviews in total.",
            "Find products whose discount price is higher than the average discount price using a subquery.",
                 
         ]
      
    selected_questions=st.selectbox('Choose a SQL question',questions)
    st.write('Dropdown questions:',len(questions))
    st.write('SQL queries:',len(sql_queries))

    if st.button('Run SQL Analysus'):
        
        if len(sql_queries)!=len(questions):
           st.error('Number of SQL queries and question do not match')
        else:
           selected_index=questions.index(selected_questions)
           selected_query=sql_queries[selected_index]
           
           st.subheader('SQL Query')
           
           st.code(selected_query,language='sql')
           
           result=run_sql_query(selected_query)

           st.subheader('SQL Results')
           st.dataframe(result,use_container_width=True)

    


# PAGE 3: DATA EXPLORER


def data_explorer():

    st.title("DataFrame Explorer")
   
   # filters
    col1,col2,col3=st.columns(3)

    with col1:
         categories=sorted(df_products['category'].dropna().unique().tolist())
         category=st.selectbox('Category',['All']+ categories)
 
    with col2:
      stock_status=st.selectbox(
          'Stock Status',['All','In Stock','Out of Stock'])
    with col3:
      rating=st.slider('Rating',min_value=0.0,max_value=5.0,value=0.0,step=0.5)

    # filter products
    filtered_df=df_products.copy()
    
    if category!='All':
         filtered_df=filtered_df[filtered_df['category']==category]

    if stock_status!='All':
         filtered_df=filtered_df[filtered_df['stock_status']==stock_status]
  
     
    filtered_df=filtered_df[filtered_df['rating']>=rating]

   # product dataset

    st.subheader('Product Dataset')
    st.dataframe(filtered_df,use_container_width=True)



# PAGE 4: CRUD OPERATIONS
import streamlit as st 
import mysql.connector

# datbase connection

def get_connection():
    conn=mysql.connector.connect(
      host='localhost',
      user='root',
      password='Shadow97!root',
      database='flipkart_db')

    return conn
   


def crud_operations():

    st.title("CRUD Operations")

    tab1,tab2,tab3,tab4=st.tabs(['Create','Read','Update','Delete'])
    with tab1:
       st.subheader('+ Add New Product')
       product_id=st.number_input('Product ID',step=1)
       product_name=st.text_input('Product Name')
       category=st.text_input('Category')
       sub_category=st.text_input('Sub_Category')
       brand=st.text_input('Brand')
       retail_price=st.number_input('Retail Price',min_value=0.0)
       discount_price=st.number_input('Discount Price',min_value=0.0)
       discount_percentage=st.number_input('Discount Percentage',min_value=0.0)
       discount_amount=st.number_input('Discount Amount',min_value=0.0)
       price_difference=st.number_input('Price Difference',min_value=0.0)
       rating=st.number_input('Rating',min_value=0.0,max_value=5.0)
       num_reviews=st.number_input('Number of Reviews',min_value=0,step=1)
       seller_name=st.text_input('Seller Name')
       stock_status=st.selectbox('Stock Status',['In stock','Out of stock','Limited Stock'])
       rating_category=st.selectbox('Rating Category',['Excellent','Good','Average'])

       if st.button('Add Product'):
           conn=get_connection()
           cursor=conn.cursor()
           query= """
           insert into flipkart_other_products
           values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
           """
      
           values=(product_id,product_name,category,sub_category,brand,retail_price,discount_price,discount_percentage,discount_amount,price_difference,rating,
                  num_reviews,seller_name,stock_status,rating_category)

           cursor.execute(query,values)
           conn.commit()
    
           st.success('Product added successfully!')
           cursor.close()
           conn.close()

    with  tab2:
        st.subheader('View Products')
        
        conn=get_connection()
        query='select * from flipkart_other_products'
        df_products=pd.read_sql(query,conn)
        st.dataframe(df_products,use_container_width=True)
        conn.close()
    with tab3:
        st.subheader('Update Products')
        product_id=st.number_input('Enter Product ID',min_value=0)
        new_price=st.number_input('New Retail Price',min_value=0.0)
        new_discount=st.number_input('New Discount Percentage',min_value=0.0)
        new_rating=st.number_input('New Rating',min_value=0.0,max_value=5.0)

        if st.button('Update Product'):
            conn=get_connection()
            cursor=conn.cursor()
            query="""update flipkart_other_products
                     set retail_price=%s,discount_percentage=%s,rating=%s
                     where product_id=%s"""
            values=(new_price,new_discount,new_rating,product_id)
            cursor.execute(query,values)
            conn.commit()
            if cursor.rowcount>0:
                st.success('Product update successfully!')
                st.rerun()

            else:
               st.warning('No product found')
 
         
            cursor.close()
            conn.close()
    with tab4:
        st.subheader('Delete Product')
        product_id=st.number_input('Enter Product ID',min_value=0,key='delete_product_id')
        if st.button('Delete Product',key='btn_delete_product'):
            conn=get_connection()
            cursor=conn.cursor()
              

            cursor.execute('delete from flipkart_other_products where product_id=%s',(int(product_id),))
          
            conn.commit()
          
            if cursor.rowcount>0:
                st.success('Product deleted successfully!')
                

            else:
               st.warning('No product found')
 
         
            cursor.close()
            conn.close()
            st.rerun()

            



# PAGE NAVIGATION


pg = st.navigation(
    [
      st.Page(dashboard, title="Dashboard", icon="📊", default=True),
      st.Page(sql_analysis, title="SQL Analysis", icon="🔍"),
      st.Page(data_explorer, title="Data Explorer", icon="📋"),
      st.Page(crud_operations, title="CRUD Operations", icon="🗄️")
    ],
    position="top"
)

pg.run()

    

import mysql.connector

def get_connection():

    conn=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Shadow97!root',
        database='flipkart_db')

    return conn

def run_query(query):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute(query)
    results=cursor.fetchall()
    columns=[col[0] for col in cursor.description]
    df=pd.DataFrame(results,columns=columns)
    cursor.close()
    conn.close()
    return df

    
    
  



          









