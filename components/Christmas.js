// Christmas decorations. Pure markup: the pictures are CSS backgrounds in
// app/christmas.css, so a phone only downloads the pieces it shows.
// Every piece is decorative and hidden from screen readers.

export function Garland() {
  return (
    <>
      <div className="xmas-garland" aria-hidden="true" />
      <span className="xmas-bells xmas-bells-l" aria-hidden="true" />
      <span className="xmas-bells xmas-bells-r" aria-hidden="true" />
    </>
  )
}

export function BannerSnow() {
  return (
    <>
      <div className="xmas-snowfall" aria-hidden="true" />
      <div className="xmas-side xmas-side-l" aria-hidden="true" />
      <div className="xmas-side xmas-side-r" aria-hidden="true">
        <p className="xmas-merry">
          Merry <span>Christmas</span>
        </p>
        <p className="xmas-wish">Happy holidays from Homebest!</p>
      </div>
    </>
  )
}

export function SantaHat() {
  return <span className="xmas-hat" aria-hidden="true" />
}

export function BannerGreeting() {
  return (
    <p className="xmas-merry-inline" aria-hidden="true">
      Merry Christmas <span>&amp; happy holidays from Homebest!</span>
    </p>
  )
}
