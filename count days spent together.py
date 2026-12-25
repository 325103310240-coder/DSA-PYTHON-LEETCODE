class Solution(object):
    def countDaysTogether(self, arriveAlice, leaveAlice, arriveBob, leaveBob):
        """
        :type arriveAlice: str
        :type leaveAlice: str
        :type arriveBob: str
        :type leaveBob: str
        :rtype: int
        """
        d5=""
        d6=""
        from datetime import datetime
        d1=datetime.strptime(arriveAlice,"%m-%d")
        d2=datetime.strptime(leaveAlice,"%m-%d")
        d3=datetime.strptime(arriveBob,"%m-%d")
        d4=datetime.strptime(leaveBob,"%m-%d")
        if d1>=d3:
            d5+=(d1.strftime("%m-%d"))
        else:
            d5+=(d3.strftime("%m-%d"))
        if d2<=d4:
            d6+=(d2.strftime("%m-%d"))
        else:
            d6+=(d4.strftime("%m-%d"))
        if d5>d6:
            return 0
        else:
            d7=datetime.strptime(d6,'%m-%d')
            d8=datetime.strptime(d5,'%m-%d')
            days=((d7-d8).days)
            return days+1
        
        
        
