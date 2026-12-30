from EmotionDetection import emotion_detector, get_emotions
import unittest

class TestEmotionDetection(unittest.TestCase):
    def test_emotion_detector(self):
        response1 = emotion_detector("I am glad this happened")
        result1 = get_emotions(response1)["dominant_emotion"]
        self.assertEqual(result1, "joy")

        response2 = emotion_detector("I am really mad about this")
        result2 = get_emotions(response2)["dominant_emotion"]
        self.assertEqual(result2, "anger")

        response3 = emotion_detector("I feel disgusted just hearing about this")
        result3 = get_emotions(response3)["dominant_emotion"]
        self.assertEqual(result3, "disgust")


        response4 = emotion_detector("I am so sad about this")
        result4 = get_emotions(response4)["dominant_emotion"]
        self.assertEqual(result4, "sadness")

        response5 = emotion_detector("I am really afraid that this will happen!")
        result5 = get_emotions(response5)["dominant_emotion"]
        self.assertEqual(result5, "fear")





if __name__ == '__main__':
    unittest.main()
