# Power BI Desktop build guide

Import quarters.csv as quarters. Set period and source to text and all other fields to numeric. Mark source as Web URL. Add a calculated column and separate measures below. The imported percentages are on a 0–100 scale.

    FY = LEFT(quarters[period],4)
    Revenue Cr = SUM(quarters[revenue])
    Operating Cr = SUM(quarters[operating])
    Net Cr = SUM(quarters[net])
    Margin = DIVIDE([Operating Cr],[Revenue Cr])
    Latest Employees = VAR p = MAX(quarters[period]) RETURN CALCULATE(MAX(quarters[employees]),quarters[period]=p)
    Latest Attrition = VAR p = MAX(quarters[period]) RETURN CALCULATE(MAX(quarters[attrition]),quarters[period]=p)/100
    Latest Utilization = VAR p = MAX(quarters[period]) RETURN CALCULATE(MAX(quarters[utilization]),quarters[period]=p)/100

Format Margin, Latest Attrition and Latest Utilization as percentages. Use FY slicer and revenue, net, margin cards. Use period ascending for line charts. Create a workforce page with latest measures and a source table. For regional mix duplicate the query, keep period and four region columns, unpivot the four regions and divide values by 100. Use period as axis, attribute as legend and value as stacked share. Check FY26 revenue 178650, margin 20.3% and ending headcount 328594 before publishing.
