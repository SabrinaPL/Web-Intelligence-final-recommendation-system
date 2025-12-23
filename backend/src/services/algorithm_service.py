import math

class AlgorithmService:
    def euclidean_distance(self, ratings1, ratings2):
        similarity = 0
        
        for rating1, rating2 in zip(ratings1, ratings2): # I use zip so that I can compare the first item in rating1 to the first item in rating2 etc
            similarity += (rating1 - rating2) ** 2
            
        return 1 / (1 + similarity)
    
    def pearson_correlation(self, ratings1, ratings2):
        n = len(ratings1)
        
        sum1 = 0
        sum2 = 0
        sum1_squared = 0
        sum2_squared = 0
        p_sum = 0
        matching_products = len(ratings1) # The lists already contain only matching products
        
        if matching_products == 0:
            return 0

        for rating1, rating2 in zip(ratings1, ratings2):
            sum1 += rating1
            sum2 += rating2
            sum1_squared += rating1 ** 2
            sum2_squared += rating2 ** 2
            p_sum += rating1 * rating2

        num = p_sum - (sum1 * sum2 / matching_products)
        den = math.sqrt(
            (sum1_squared - (sum1 ** 2) / matching_products) *
            (sum2_squared - (sum2 ** 2) / matching_products)
        )
        
        if den == 0 or n < 2: # Added to solve 'float division by zero'-bug (if users have zero variance and den becomes 0)
            return 0
        
        return num / den
