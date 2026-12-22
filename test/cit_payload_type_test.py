import unittest

from capmonstercloudclient.requests import RecognitionComplexImageTaskRequest


class RecognitionPayloadTypeTest(unittest.TestCase):
    images = ["your_audio_base64"]

    def test_payload_type_goes_into_metadata(self):
        request = RecognitionComplexImageTaskRequest(
            imagesBase64=self.images,
            metadata={"Task": "bills_audio", "PayloadType": "Audio"},
        )
        task = request.getTaskDict()
        self.assertEqual(task["metadata"], {"Task": "bills_audio", "PayloadType": "Audio"})
        self.assertEqual(task["class"], "recognition")

    def test_payload_type_is_optional(self):
        request = RecognitionComplexImageTaskRequest(
            imagesBase64=self.images, metadata={"Task": "shein"}
        )
        self.assertNotIn("PayloadType", request.getTaskDict()["metadata"])

    def test_payload_type_with_task_argument(self):
        request = RecognitionComplexImageTaskRequest(
            imagesBase64=self.images,
            metadata={"Task": "mathsum", "TaskArgument": "10", "PayloadType": "Audio"},
        )
        self.assertEqual(request.getTaskDict()["metadata"]["TaskArgument"], "10")

    def test_unknown_metadata_key_is_still_rejected(self):
        with self.assertRaises(TypeError):
            RecognitionComplexImageTaskRequest(
                imagesBase64=self.images,
                metadata={"Task": "bills_audio", "Unknown": "x"},
            )


if __name__ == "__main__":
    unittest.main()
