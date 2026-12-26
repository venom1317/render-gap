# render-gap

Audit a text list of rendered frame filenames before encoding. Groups by prefix, digit width and extension. Missing ranges are inferred only between observed frames. File contents are never opened.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
shot_0001.png
shot_0004.png
shot_0004.png
~~~

### Expected JSON

~~~json
{
  "shot_####.png": {
    "unique": 2,
    "missing_inclusive": [
      [
        2,
        3
      ]
    ],
    "duplicates": [
      4
    ]
  }
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
