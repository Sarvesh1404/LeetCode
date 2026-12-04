import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:

        users = self.following[userId] | {userId}
        heap = []

        for user in users:
            tweets = self.tweets[user]

            if tweets:
                index = len(tweets) - 1
                time, tweetId = tweets[index]

                heapq.heappush(
                    heap, (-time, tweetId, user, index)
                )

        result = []

        while heap and len(result) < 10:
            time, tweetId, user, index = heapq.heappop(heap)

            result.append(tweetId)

            if index > 0:
                index -= 1
                next_time, next_tweet = self.tweets[user][index]

                heapq.heappush(
                    heap,
                    (-next_time, next_tweet, user, index)
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)