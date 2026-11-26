
with trips as (

    select *
    from {{ ref('stg_trips') }}

),

classified as (

    select
        case
            when status != 'completed' or status is null
                then 'not_completed'

            when started_at is null
                 or ended_at is null
                 or ended_at <= started_at
                then 'invalid_time'

            else 'kept'
        end as category

    from trips

)

select
    count(*) as total,

    sum(case
        when category = 'not_completed' then 1
        else 0
    end) as dropped_not_completed,

    sum(case
        when category = 'invalid_time' then 1
        else 0
    end) as dropped_invalid_time,

    sum(case
        when category = 'kept' then 1
        else 0
    end) as kept

from classified
