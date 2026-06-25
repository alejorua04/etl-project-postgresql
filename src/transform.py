def transform(df):

    df['address_street'] = df['address'].apply(lambda x: x['street'])
    df['address_suite'] = df['address'].apply(lambda x: x['suite'])
    df['address_city'] = df['address'].apply(lambda x: x['city'])
    df['address_zipcode'] = df['address'].apply(lambda x: x['zipcode'])

    df['address_geo_lat'] = df['address'].apply(lambda x: float(x['geo']['lat']))
    df['address_geo_lng'] = df['address'].apply(lambda x: float(x['geo']['lng']))

    df['company_name'] = df['company'].apply(lambda x: x['name'])
    df['company_catchPhrase'] = df['company'].apply(lambda x: x['catchPhrase'])
    df['company_bs'] = df['company'].apply(lambda x: x['bs'])

    return df[
        [
            'id',
            'name',
            'username',
            'email',
            'address_street',
            'address_suite',
            'address_city',
            'address_zipcode',
            'address_geo_lat',
            'address_geo_lng',
            'phone',
            'website',
            'company_name',
            'company_catchPhrase',
            'company_bs'
        ]
    ]