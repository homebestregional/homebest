// Seasonal look for the shop.
//
// To turn the Christmas look off before the end date, set CHRISTMAS_ON to
// false. It also switches itself off on CHRISTMAS_ENDS, with no deploy:
// shop pages rebuild every 5 minutes and read the date each time.
// The art lives in public/season/ (redraw it with scripts/christmas-art.py)
// and all the styles are in app/christmas.css, scoped under .xmas.

export const CHRISTMAS_ON = true
export const CHRISTMAS_ENDS = '2027-01-07T00:00:00+03:00' // Nairobi time

export function isChristmas(now = new Date()) {
  return CHRISTMAS_ON && now < new Date(CHRISTMAS_ENDS)
}
