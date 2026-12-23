from pyspark.sql import functions as f

df = spark.read.table('repo_commits')

df = df.withColumn("message",f.trim(f.col("message"))).withColumn("message_length",f.length(f.trim(f.col("message")))).filter(f.col('message').isNotNull()).filter(f.length(f.col('message'))>0)
  
avvg_len = df.agg(f.avg('message_length')).collect()[0][0]
print(avvg_len)
df= df.filter(f.col('message_length') > avvg_len).orderBy(f.col('message_length').desc()).select('author','message','message_length')

df.show(100,False)
