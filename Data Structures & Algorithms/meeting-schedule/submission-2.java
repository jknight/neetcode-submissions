/**
 * Definition of Interval:
 * public class Interval {
 *     public int start, end;
 *     public Interval(int start, int end) {
 *         this.start = start;
 *         this.end = end;
 *     }
 * }
 */

class Solution {
    public boolean canAttendMeetings(List<Interval> intervals) {
        // A conflict occurs when the previous meeting ends after the next meeting starts.
        if( intervals.size() < 2) return true;

        intervals.sort( (x,y) -> x.start - y.start );
        for(int i = 0; i < intervals.size() - 1; i++) { 
            var interval = intervals.get(i);
            var next = intervals.get(i+1);
            if(interval.end > next.start) return false;
        }
        return true;
    }
}
