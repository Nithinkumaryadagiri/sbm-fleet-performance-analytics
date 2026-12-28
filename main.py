def score(values):
    return round(sum(values)/len(values),3) if values else 0.0
def flag(value,threshold):
    return value>=threshold
if __name__=='__main__':
    print({'average':score([0.8,0.9,0.7]),'alert':flag(0.9,0.85)})
