import pandas as pd
from io import StringIO

class SalesData:
    def __init__(self, file):
        self.df = pd.read_csv(file)
        
        self.df["Order Date"] = pd.to_datetime(self.df["Order Date"])

    def show_head(self, row):
        if row > 0:
            return self.df.head(row)
        return "Please Enter a Valid number"

    def show_tail(self, rows):
        if rows > 0:
            return self.df.tail(rows)
        return "Please Enter a Valid number"

    def show_info(self):
        buffer = StringIO()
        self.df.info(buf=buffer)
        return buffer.getvalue()

    def show_statistics(self):
        return self.df.describe()
    
    def show_columns(self):
        return self.df.columns
    def show_rownumber(self,row):
        return self.df.iloc[[row]]
    
    def show_null(self):
        
        return self.df.isnull().sum()       
    
    def dupli(self):
        
        return self.df.duplicated().sum()
    
    def dupli_rows(self):
        
        return self.df[self.df.duplicated()]
    
    def total_sales(self):
        return self.df["Sales"].sum()
    
    def total_profit(self):
        return self.df["Profit"].sum()
    
    def total_loss(self):
        return -self.df.loc[self.df["Profit"]<0,"Profit"].sum()
       
    
    def total_quantity(self):
        return self.df["Quantity"].sum()
    
    def avg_sale(self):
        return self.df["Sales"].mean()
    
    def avg_profit(self):
        return self.df["Profit"].mean()
    
    def catagory_analysis(self):
        result= self.df.groupby("Category")[["Profit","Sales"]].sum()
        return result
    
    def region_analysis(self):
        result1 = self.df.groupby("Region")[["Profit","Sales"]].sum()
        return result1
    
    def  segment_analysis(self):
        result2 = self.df.groupby("Segment")[["Profit","Sales"]].sum()
        return result2
    
    def sub_catagory_analysis(self):
        result3 =self.df.groupby("Sub-Category")[["Profit","Sales"]].sum()
        return result3
    
    
    def filter_data(self, region, segment, category, sub_category):

        filtered_df = self.df.copy()

        if region != "All":
            region_data = filtered_df[filtered_df["Region"] == region]
        else:
            region_data = filtered_df

        if segment != "All":
            segment_data = region_data[region_data["Segment"] == segment]
        else:
            segment_data = region_data

        if category != "All":
            category_data = segment_data[segment_data["Category"] == category]
        else:
            category_data = segment_data

        if sub_category != "All":
            sub_category_data = category_data[category_data["Sub-Category"] == sub_category]
        else:
            sub_category_data = category_data

        return sub_category_data
    
    def filtered_loss(self, filtered_df):
        
        return -filtered_df.loc[filtered_df["Profit"] < 0, "Profit"].sum()
    
    def catagory_filter(self, cat_filter):
        result = cat_filter.groupby("Category")[["Sales","Profit"]].sum()
        return result
    
    def region_filter(self, reg_filter):
        result = reg_filter.groupby("Region")[["Sales","Profit"]].sum()
        return result
    
    def segment_filter(self, seg_filter):
        result = seg_filter.groupby("Segment")[["Sales","Profit"]].sum()
        return result
    
    def sub_catagory_filter(self, sub_filter):
        result = sub_filter.groupby("Sub-Category")[["Sales","Profit"]].sum()
        return result
    
    def top_product(self, filtered_df):
        result = filtered_df.groupby("Sub-Category")["Sales"].sum()
        result = result.sort_values(ascending=False)
        return result.head(5)
    
    def bottom_product(self, filtered_df):
        result = filtered_df.groupby("Sub-Category")["Sales"].sum()
        result = result.sort_values(ascending=True)
        return result.head(5)
    
    def top_customers(self, filtered_df):
        result = filtered_df.groupby("State")["Sales"].sum()
        result = result.sort_values(ascending=False)
        return result.head(5)
    
    def monthly_analysis(self, filtered_df):
        result = filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )[["Sales", "Profit"]].sum()

        return result
    
