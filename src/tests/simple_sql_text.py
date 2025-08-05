def test_simple_sql(spark):
    """Test basic SQL functionality before trying complex window functions"""
    from collections import namedtuple
    
    Actors = namedtuple("Actors", "actor year quality_class is_active")
    
    input_data = [
        Actors("Brad Pitt", 2001, 'good', True),
        Actors("Brad Pitt", 2002, 'star', True),
    ]
    
    input_df = spark.createDataFrame(input_data)
    input_df.createOrReplaceTempView("actors")
    
    # Simple query first
    simple_query = """
    SELECT actor, year, quality_class, is_active 
    FROM actors 
    ORDER BY year
    """
    
    try:
        result_df = spark.sql(simple_query)
        print("Simple query works!")
        rows = result_df.collect()
        for row in rows:
            print(row)
        return True
    except Exception as e:
        print(f"Simple query failed: {e}")
        return False